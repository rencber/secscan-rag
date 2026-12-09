#!/usr/bin/env python3
"""Agentic, offline zero-day scanner: recon -> retrieve -> check -> hunt -> verify -> report.

Usage:
  python scan.py path/to/file.c
  python scan.py path/to/project/ --out report.md
  python scan.py file.py --fast          # skip the open-ended HUNT pass
  python scan.py file.py --no-verify     # skip the second (verification) LLM pass

Agent steps for each source file:
  1. RECON    tools: regex marks risky sinks and attacker input sources;
              patterns that are safe by construction are filtered out in code
  2. RETRIEVE RAG lookup: the knowledge-base section for the sink's CWE plus the
              nearest sections by embedding (nomic-embed-text, cosine)
  3. CHECK    local LLM answers one focused question per sink: exploitable?
  4. HUNT     open-ended LLM pass per code window for logic / authz / zero-day
              bugs that regex cannot see
  5. VERIFY   a second LLM call confirms or rejects every candidate
  6. REPORT   Markdown + JSON
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

from ragcore import LLM_MODEL, chat, load_index, retrieve

LANG = {
    ".c": "C", ".h": "C", ".cc": "C++", ".cpp": "C++", ".hpp": "C++", ".py": "Python",
    ".js": "JavaScript", ".mjs": "JavaScript", ".ts": "TypeScript", ".jsx": "JavaScript",
    ".tsx": "TypeScript", ".php": "PHP", ".java": "Java", ".go": "Go", ".rb": "Ruby",
    ".rs": "Rust", ".cs": "C#", ".kt": "Kotlin", ".sh": "Shell",
    ".cxx": "C++", ".hh": "C++", ".cjs": "JavaScript", ".vue": "JavaScript", ".svelte": "JavaScript",
    ".scala": "Scala", ".sc": "Scala", ".swift": "Swift", ".kts": "Kotlin", ".groovy": "Groovy", ".gradle": "Groovy",
    ".dart": "Dart", ".pl": "Perl", ".pm": "Perl", ".lua": "Lua", ".m": "Objective-C", ".mm": "Objective-C",
    ".vb": "VB.NET", ".fs": "F#", ".ex": "Elixir", ".exs": "Elixir", ".erl": "Erlang", ".jl": "Julia",
    ".r": "R", ".ps1": "PowerShell", ".bash": "Shell", ".zsh": "Shell",
}
SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build", "vendor"}

# ----------------------------------------------------------------- step 1: recon tool
SINKS = [
    (r"\{\s*\.\.\.\s*(args|input|params|payload|body|data)(\.(input|data|body|attributes|changes))?\s*[,}]", "client-supplied object spread into a model update (mass assignment)", "CWE-915"),
    (r"\b(client|http|httpClient|session|requests)\.(Get|Post|Head|get|post|head)\s*\(\s*(src|url|u|target|link|source|endpoint|uri|addr|raw|href)\s*[,)]", "server-side request to a URL passed in as a parameter", "CWE-918"),
    (r"getInstance\s*\(\s*\"(MD5|SHA-?1|SHA-?256|SHA-?512)\"\s*\)\s*\.digest\s*\(\s*(pw|pwd|pass\w*|password\w*|secret)\b|\b(sha256|sha512|SHA256|SHA512)\w*\s*\(\s*(pw|pwd|pass\w*|password\w*)\b", "password hashed with a fast unsalted hash", "CWE-916"),
    (r"(?i)Sprintf\s*\(\s*\"[^\"]*\b(select|insert|update|delete|where|order\s+by|group\s+by|limit)\b[^\"]*%[sv]", "SQL text built with Sprintf", "CWE-89"),
    (r"\.(updateValue|readerForUpdating|convertValue)\s*\(\s*\w+\s*,\s*\w+\s*\)|\bBeanUtils\.populate\s*\(", "request map merged into an entity (mass assignment)", "CWE-915"),
    (r"(return|echo|print)\s+('[^']*<\w+[^']*'|\"[^\"]*<\w+[^\"]*\")\s*\.\s*\$(?!\w*(safe|html|esc|clean))\w+", "variable concatenated into HTML without escaping", "CWE-79"),
    (r"\bredirect_to\s+(?![\"':])[^,\n]+,\s*allow_other_host:\s*true", "redirect allowed to any host with a computed target", "CWE-601"),
    (r"\b(int16_t|int8_t|short|signed\s+char|Int16|i16)\s+\w*(len|size|count|length|n)\w*\s*=\s*\(?\s*(int16_t|short)?\)?\s*\(?\s*\w+\[", "signed length decoded from input bytes (negative values pass upper-bound checks)", "CWE-195"),
    (r"\.(findUnique|findFirst|findOne|findByPk)\s*\(\s*\{\s*where\s*:\s*\{\s*id\s*:", "record fetched only by id (ownership checked?)", "CWE-639"),
    (r"\{\s*\.\.\.\s*(req|request|ctx\.request)\.body\b|\.\.\.\s*(req|request)\.body\s*[,}]", "whole request body spread into a model update (mass assignment)", "CWE-915"),
    (r"\w*(balance|Balance|stock|Stock|available|Available|limit|Limit)\w*\s*(<|>|<=|>=)\s*\w+\.(amount\w*|quantity|qty|units|cents|points|credits)\b", "amount compared with a balance but never checked to be positive", "CWE-840"),
    (r"\bJWT\.decode\s*\(\s*\w+\s*\)", "JWT decoded without signature verification", "CWE-347"),
    (r"(?i)\b(post|get|put|delete|patch|route)\s*\(\s*[\"']/admin\b[^\"']*[\"']", "admin endpoint (role checked?)", "CWE-862"),
    (r"(>=|<=)\s*\w+\.(amount|quantity|qty|units)\b|\b\w+\.(amount|quantity|qty|units)\s*(<=|>=)\s*\w*(balance|stock|limit|available)", "amount compared with a balance but never checked to be positive", "CWE-840"),
    (r"(?i)[\"']SELECT\s[^\"']*\bFROM\s+\w+\s+WHERE\s+id\s*=\s*(\?|%s|:\w+|\$1)\s*[\"']", "row fetched only by id (ownership checked?)", "CWE-639"),
    (r"(?i)\b\w*(token|code|otp|secret|nonce|password|passwd)\w*\s*=\s*(rand|Random\.rand|mt_rand|Math\.random|random\.randint|random\.choice|random\.random)\s*\(", "security token from a non-cryptographic random generator", "CWE-338"),
    (r"\bredirect(_to)?\s*\(?\s*params\[|\bredirect\s*\(\s*request\.(args|GET|query_params)", "redirect to a URL taken from the request", "CWE-601"),
    (r"->(forceFill|fill|update|create)\s*\(\s*\$request->(all|except|input|post)\s*\(|\.(update|create|assign_attributes)\s*\(\s*params\.permit!", "model filled with all request fields (mass assignment)", "CWE-915"),
    (r"TypeNameHandling\s*=\s*TypeNameHandling\.(Auto|All|Objects|Arrays)", "Json.NET type name handling enabled (deserialization gadgets)", "CWE-502"),
    (r"\.objects\b[^\n]*\.get\s*\(\s*(pk|id)\s*=\s*\w+\s*\)", "Django object fetched by id without an owner filter", "CWE-639"),
    (r"RequireSignedTokens\s*=\s*false|ValidateIssuerSigningKey\s*=\s*false|SignatureValidator\s*=\s*\(|ValidateIssuer\w*\s*=\s*false[^\n]*ValidateAudience\s*=\s*false", "JWT signature validation disabled", "CWE-347"),
    (r"\brand\.(New|Seed)\s*\(\s*(rand\.NewSource\s*\(\s*)?time\.Now\(\)|\bsrand\s*\(\s*time\s*\(", "math/rand seeded with the clock (predictable)", "CWE-338"),
    (r"(?i)\b\w*(key|secret|iv|salt)\w*\s*=\s*(Encoding\.\w+\.GetBytes|\"[^\"]*\"\.(getBytes|toByteArray|encode)|bytes\.fromhex|b)\s*\(?\s*[\"'][^\"']{8,}[\"']", "encryption key/secret written into the source", "CWE-798"),
    (r"<\?=\s*\$(?!\w*(esc|safe|clean|html))\w+(\[[^\]]+\])*\s*\?>|<\?php\s+echo\s+\$\w+(\[[^\]]+\])*\s*;?\s*\?>", "value echoed into HTML without escaping", "CWE-79"),
    (r"\.(innerHTML|outerHTML)\s*\+?=\s*`[^`]*\$\{(?!\s*(escape\w*|esc\w*|sanitize\w*|DOMPurify\.\w+|encode\w*|String\(\w+\.id\))\s*\()", "HTML built from a template literal with unescaped values", "CWE-79"),
    (r"(?i)\b(md5|sha1)\w*\.(ComputeHash|digest|update|hexdigest)\s*\([^)]*\b(pw|pwd|pass\w*|password\w*)\b|\b(hashlib\.(md5|sha1)|md5|sha1)\s*\(\s*(pw|pwd|pass\w*|password\w*)\b", "password hashed with a fast unsalted hash", "CWE-916"),
    (r"(?i)\b(order\s+by|group\s+by|limit|offset)\s+\$[a-z_]\w*", "SQL fragment taken from a PHP/shell variable", "CWE-89"),
    (r"\b\w+\.(Find|Get|Load|Fetch)\w*\(\s*(r\.Context\(\)|ctx|c\.Request\.Context\(\))\s*,\s*\w*[iI][dD]\s*\)", "object loaded by id from the URL (ownership checked?)", "CWE-639"),
    (r"\.(Post|Get|Do|PostForm|Head|post|get|request)\s*\(\s*(req|body|input|payload|params|data|dto)\.\w*(url|URL|Url|callback|Callback|webhook|Webhook|endpoint|Endpoint|target|Target|Source|source|Src|src|Link|link|Feed|feed|Image|image|Avatar|avatar)\b", "server-side request to a URL taken from the request", "CWE-918"),
    (r"(?<![\w.])Random\s*\(\s*(System\.(currentTimeMillis|nanoTime)|time|Date|DateTime|Environment\.TickCount|\d)", "non-cryptographic random generator with a guessable seed", "CWE-338"),
    (r"\.(set|assign|update|merge|fill|patch|updateAttributes|setAttributes)\s*\(\s*(req|request|ctx\.request)\.body\s*\)", "model updated directly from the request body (mass assignment)", "CWE-915"),
    (r"\$\"[^\"]*\(\w+=\*?\{[A-Za-z_]|\(\w+=\*?\"\s*\+\s*[a-z_]", "LDAP filter built from a variable", "CWE-90"),
    (r"(?i)\b(SECRET_KEY|secret_key|JWT_SECRET|jwt_secret|SESSION_SECRET|session_secret|signing_key|SIGNING_KEY)[\"']?\]?\s*[=:]\s*[\"'][^\"'\s]{8,}[\"']", "signing/session secret written into the source", "CWE-798"),
    (r"(?i)\bf[\"']\s*(order\s+by|group\s+by|limit|offset|where|and|or)\b[^\"'\n]*\{|[\"']\s*(order\s+by|group\s+by|limit)\s*[\"']\s*\+\s*[a-z_]|`[^`]*\b(order\s+by|group\s+by|limit)\s*\$\{", "SQL fragment (ORDER BY / WHERE / LIMIT) built from a variable", "CWE-89"),
    (r"\b\w*(repo|Repo|repository|Repository|dao|Dao)\w*\.(findById|getById|findOne|getOne|get)\s*\(\s*\w+\s*\)|\b\w+\.(findById|getById|findByIdOrNull)\s*\(\s*\w*[iI]d\s*\)", "object loaded by id from the URL (ownership checked?)", "CWE-639"),
    (r"NetworkCredential\s*\(\s*\"[^\"]*\"\s*,\s*\"[^\"]{4,}\"|PasswordAuthentication\s*\(\s*\"[^\"]*\"\s*,\s*\"[^\"]{4,}\"|\.(setPassword|set_password)\s*\(\s*[\"'][^\"']{4,}[\"']|\bauth\s*=\s*\(\s*[\"'][^\"']+[\"']\s*,\s*[\"'][^\"']{4,}[\"']\s*\)", "credentials written into the source", "CWE-798"),
    (r"Access-Control-Allow-Origin[\"']?\s*[,:=]\s*\$?\w*(origin|Origin|ORIGIN)\b|Access-Control-Allow-Origin[^\n]*(req\.headers\.origin|request\.headers\[|HTTP_ORIGIN|Header\.Get\(\"Origin\"\))", "CORS: request Origin reflected (dangerous together with credentials)", "CWE-942"),
    (r"\bJWT\.decode\s*\([^)]*,\s*(nil|null|None|false|''|\"\")\s*,\s*false|\bjwt\.decode\s*\([^)]*verify\s*[:=]\s*(false|False)|\bjwt\.decode\s*\(\s*\w+\s*\)(?!\s*\.)|\bdecode_token\s*\([^)]*verify\s*=\s*False", "JWT decoded without signature verification", "CWE-347"),
    (r"\b(getConnection|create_engine|psycopg2\.connect|mysql\.connector\.connect|pymysql\.connect|sql\.Open|mongoose\.connect|createConnection|new\s+SqlConnection)\s*\([^)]*(:[^@/\s:\"']{4,}@|,\s*\"[^\"]+\"\s*,\s*\"[^\"]{6,}\"\s*\)|(password|pwd)\s*[=:]\s*[\"'][^\"']{4,})", "database credentials hard-coded in the connect call", "CWE-798"),
    (r"(?<![\w.])Random\s*\(\s*\)|\bMath\.random\s*\(\)\s*\.toString\s*\(\s*36|\bkotlin\.random\.Random\b|\bRandom\.Default\b", "non-cryptographic random generator", "CWE-338"),
    (r"(?i)(SELECT|UPDATE|DELETE|INSERT|Exec|Query|find|update)[^\n]*\b(req|body|input|payload|dto)\.(from|source|src|owner)_?(account|acct|wallet|user)_?(id)?\b", "object/account id taken from the request body and used in a query (no ownership check?)", "CWE-639"),
    (r"(?i)\b(select\b[^\"'\n]*\bfrom|insert\s+into|update\s+\w+\s+set|delete\s+from)\b[^\n]*([\"']\s*\+\s*[\w(]|[\"']\s*\.\s*\$|[\"']\s*\.\.\s*\w)", "SQL text concatenated with a variable", "CWE-89"),
    (r"\b(SYSTEM|POPEN|EXECL|EXECLP|EXECV|EXECVP|SPAWNL|SPAWNLP)\s*\(", "shell / process execution (macro)", "CWE-78"),
    (r"\[[^\]\"\n]*=\s*'\"\s*\+|\"//?\w[\w/]*\[[^\]\"]*'\"\s*\+", "XPath expression built by concatenation", "CWE-643"),
    (r"\b(STAT|LSTAT|access|stat|lstat)\s*\([^)]*\)[^;\n]*(==|!=)\s*-?\d|\bFile\.Exists\s*\(|os\.path\.(exists|isfile)\s*\([^)]*\)\s*:", "check of a file before using it (time-of-check / time-of-use race)", "CWE-367"),
    (r"\b(printf|vprintf|syslog)\s*\(\s*[a-z_]\w*\s*\)|\b(fprintf|sprintf|vfprintf)\s*\(\s*\w+\s*,\s*[a-z_]\w*\s*\)|\bsnprintf\s*\([^,]+,[^,]+,\s*[a-z_]\w*\s*\)", "format string is a variable", "CWE-134"),
    (r"`[^`]*(^|\s)--?\w[\w-]*[\s=]+[\"']?\$\{|\b(execAsync|execP|run|sh|shell)\s*\(\s*`[^`]*\$\{|promisify\s*\(\s*(child_process\.)?exec\s*\)", "shell command line built from interpolated values", "CWE-78"),
    (r"^\s*\"text/template\"", "HTML rendered with text/template (no auto-escaping)", "CWE-79"),
    (r"(HasPrefix|startsWith|startswith|start_with\?)\s*\(\s*(\w+\s*,\s*)?[\"']/[\"']\s*\)", "redirect target only checked for a leading '/' (//evil.com, /\\evil.com pass)", "CWE-601"),
    (r"\b\w*([eE]ngine|[sS]cript|nashorn|interp\w*)\.eval\s*\(|\.evaluateScript\s*\(|\bnew\s+Function\s*\(|\bvm\.run\w*\s*\(|\bpandas\.eval\s*\(|\bpd\.eval\s*\(", "dynamic code evaluation", "CWE-94"),
    (r"\bif\s*\(\s*[\w>.\-]+\s*>\s*[A-Z_][A-Z0-9_]*\s*\)", "bounds check with > against the array size (off-by-one: index == SIZE passes)", "CWE-193"),
    (r"(?i)\b(body|req\.body|req|request\.json|params|dto|input|payload)\.(quantity|qty|amount|count|price|units)\b", "client-supplied quantity/amount used without a positive-value check", "CWE-1284"),
    (r"(?i)\b(alg|algorithm)\w*\s*(!=|==|!==|===)\s*[\"']none[\"']|[\"']none[\"']\s*(!=|==|!==|===)\s*\w*alg", "JWT 'none' algorithm handled (signature skipped)", "CWE-347"),
    (r"CipherMode\.ECB|AES/ECB|\"ECB\"|aes-\d+-ecb|Cipher\.getInstance\s*\(\s*\"(AES|DES|DESede)\"\s*\)", "ECB mode / default ECB cipher", "CWE-327"),
    (r"\(\w+=(%s|\{\d*\}|\"\s*\+|\$\{|#\{)|ldap_search\s*\(|\bDirectorySearcher\b[^;]*Filter\s*=", "LDAP filter built from a string", "CWE-90"),
    (r"\b\w*[xX][pP]ath\w*\.(evaluate|compile)\s*\(\s*(?![\"'])|\bselect(Nodes|SingleNode)\s*\(\s*(?![\"'])|\.xpath\s*\(\s*(?![\"'])|\[@\w+='\"\s*[+)]|\.append\(\s*\"'\]", "XPath expression built from a variable", "CWE-643"),
    (r"\b\w+\[(key|k|prop|p|name|attr)\]\s*=\s*\w+\[\1\]|\b(merge|deepAssign|deepMerge|extend|assignDeep|setPath|setIn)\w*\s*\(\s*\w+(\.\w+)*\s*,\s*req\.(body|query)", "recursive merge / dynamic key assignment from user object (prototype pollution)", "CWE-1321"),
    (r"\b(u?int(8|16|32)?_t|unsigned(\s+int)?|int|long)\s+\w+\s*=\s*(\(\w+\)\s*)?[\w>.\-\[\]]+\s*\*\s*(\(\w+\)\s*)?[\w>.\-\[\]]+", "size computed as a product in a fixed-width integer (can wrap)", "CWE-190"),
    (r"\b(Try)?UpdateModel(Async)?\s*\(\s*\w+\s*\)|\bBeanUtils\.(copyProperties|populate)\s*\(|\.update\(\s*params\.permit!|\bObject\.assign\s*\(\s*\w+\s*,\s*req\.body", "model updated from all request fields (mass assignment)", "CWE-915"),
    (r"(?i)\b\w*(key|token|secret|signature|sig|hmac|digest|mac)\w*\s*(==|===|!=|!==|\.Equals\s*\(|\.equals\s*\()\s*_?[\w.]*(key|token|secret|signature|sig|hmac|digest|mac|expected)\w*\b", "secret compared with a non-constant-time comparison", "CWE-208"),
    (r"\bstrncat\s*\(\s*(\w+)\s*,[^;]*sizeof\s*\(?\s*\1\b", "strncat bounded by the WHOLE buffer size (must be the remaining space)", "CWE-787"),
    (r"\bPath\.Combine\s*\(|\bPhysicalFile\s*\(|\bFile\.(ReadAll\w+|Open\w*)\s*\(\s*[a-z]", "file path built from a variable (path traversal?)", "CWE-22"),
    (r"XmlResolver\s*=\s*new|DtdProcessing\s*=\s*DtdProcessing\.Parse|resolve_entities\s*=\s*True|no_network\s*=\s*False|setExpandEntityReferences\s*\(\s*true|XMLConstants\.ACCESS_EXTERNAL_DTD\s*,\s*\"all\"", "XML parser with external entities enabled (XXE)", "CWE-611"),
    (r"\bjwt\.(Parse|ParseWithClaims)\s*\(|jwt\.decode\s*\([^)]*verify\s*=\s*False|verify_signature[\"']?\s*:\s*False|algorithms\s*=\s*\[[^\]]*[\"']none[\"']", "JWT parsed without pinning the signing algorithm / verification", "CWE-347"),
    (r"\.(where|order|reorder|find_by_sql|select|joins|group|having|pluck|exists\?|delete_all|update_all)\s*\(\s*\"[^\"]*#\{", "ActiveRecord SQL built with string interpolation", "CWE-89"),
    (r"\b(public_send|send|__send__|try|constantize|safe_constantize)\s*\(?\s*params\b|\.constantize\b|getattr\s*\(\s*\w+\s*,\s*request\.|Class\.forName\s*\(\s*req", "attacker chooses the method / class to call (unsafe reflection)", "CWE-470"),
    (r"createHash\s*\(\s*['\"](md5|sha1|sha256|sha512)['\"]\s*\)[^;\n]*pass|hashlib\.\w+\s*\([^)]*\bpw\b", "fast hash used for passwords", "CWE-916"),
    (r"autoescape\s*=\s*False|\bMarkup\s*\(\s*[a-z]|\|\s*safe\s*\}\}|mark_safe\s*\(", "HTML auto-escaping disabled", "CWE-79"),
    (r"\b\w*(template|tpl|tmpl|fmt|pattern|format_str|message|msg)\w*\.format(_map)?\s*\(", "user-supplied format template (str.format attribute access leaks objects)", "CWE-1336"),
    (r"\[\s*\w+\s*\([^()\n]*\)\s*%\s*\w+\s*\]", "array index = function result % N (negative if the result is signed)", "CWE-129"),
    (r"read_pickle\s*\(|joblib\.load\s*\(|dill\.loads?\s*\(|shelve\.open\s*\(|numpy\.load\s*\([^)]*allow_pickle\s*=\s*True|np\.load\s*\([^)]*allow_pickle\s*=\s*True|cloudpickle\.loads?", "pickle-based deserialization", "CWE-502"),
    (r"\bf\"[^\"]*\b(SELECT|INSERT|UPDATE|DELETE|WHERE)\b[^\"]*\{|\bf'[^']*\b(SELECT|INSERT|UPDATE|DELETE|WHERE)\b[^']*\{", "SQL built with an f-string", "CWE-89"),
    (r"(/|r?[\"'])[^\"'/\n]*\((?:[^()\n]|\\.)*[+*]\)[+*{]", "regex with nested quantifier (catastrophic backtracking)", "CWE-1333"),
    (r"@RequestBody\s+(?!\w*(Dto|DTO|Request|Form|Command|Input|Payload)\b)[A-Z]\w*\s+\w+", "request body bound directly to a domain entity (mass assignment)", "CWE-915"),
    (r"\b\w*(url|host|origin|domain|netloc)\w*\.(startswith|endswith|startsWith|endsWith)\s*\(|[\"'][\w.-]+\.(com|net|org|io|dev)[^\"']*[\"']\s+(not\s+)?in\s+\w*(url|host|netloc)|\b\w*(url|host)\w*\.(includes|indexOf|contains)\s*\(", "URL allowlist by prefix/substring (bypass: trusted.com.evil.io, user@evil, //evil)", "CWE-918"),
    (r"(?i)\b(iv|nonce|salt)\s*=\s*b?[\"'][^\"']*[\"']|\b(iv|nonce)\s*=\s*b?[\"'][^\"']*[\"']\s*\*|AES\.new\s*\([^)]*,\s*[A-Z_]*IV\b|new\s+IvParameterSpec\s*\(\s*new\s+byte", "fixed IV / nonce / salt", "CWE-329"),
    (r"\brandom\.(getrandbits|randrange|sample|shuffle|uniform|choices)\s*\(|\bmt_rand\s*\(|\brand\(\)|new\s+Random\s*\(", "non-cryptographic random", "CWE-338"),
    (r"(SELECT|INSERT|UPDATE|DELETE)\b[^\"\n]*\$\{?[a-zA-Z_]", "SQL built with string interpolation ($var)", "CWE-89"),
    (r"\bstrcmp\s*\(\s*\$_(GET|POST|REQUEST|COOKIE)|\b(strcmp|strcasecmp)\s*\([^)]*\)\s*==\s*0", "strcmp on request data (array input returns NULL == 0)", "CWE-697"),
    (r"\bProcess\.Start\s*\(|%x\(|`[^`]*#\{", "process execution", "CWE-78"),
    (r"BinaryFormatter|LosFormatter|NetDataContractSerializer|\.Deserialize\s*\(|Marshal\.load|YAML\.(unsafe_)?load\s*\(|ObjectInputStream|XMLDecoder|jsonpickle\.decode", "native deserialization", "CWE-502"),
    (r"\bFileResponse\s*\(|send_from_directory|\.write_(bytes|text)\s*\(|createReadStream\s*\(|createWriteStream\s*\(|\breadfile\s*\(|file_get_contents\s*\(\s*[^'\"]|file_put_contents\s*\(|File\.(open|read|write|join)\s*\(|\bsend_file\b|unpack_archive\s*\(|[\w)\]]\s*/\s*[\"'][^\"']*[\"']\s*/\s*[a-z_][\w.]*", "file path from variable (path traversal?)", "CWE-22"),
    (r"\bhttpx\.|urllib\.request|aiohttp|Net::HTTP|URI\.open|\bWebClient\b|HttpWebRequest|RestTemplate|\bgot\s*\(", "outbound request", "CWE-918"),
    (r"(?i)header\s*\(\s*[\"']Location|\.header\s*\(\s*[\"']Location[\"']\s*,\s*[a-z_]|sendRedirect\s*\(|redirect_to\s+params", "redirect to variable target", "CWE-601"),
    (r"template\.HTML\s*\(|\.html_safe\b|\braw\s*\(|Html\.Raw\s*\(|th:utext|\{\{\{", "escaping disabled", "CWE-79"),
    (r"(?i)\b\w*(secret|passw|api_?key|token|_key|private_?key)\w*\s*[:=]\s*b?[\"'][A-Za-z0-9_\-+/=]{12,}[\"']", "hard-coded secret", "CWE-798"),
    (r"(?i)\b(hashlib\.(md5|sha1|sha224|sha256|sha512)|md5|sha1|MessageDigest\.getInstance)\s*\([^)]*pass", "fast hash used for passwords", "CWE-916"),
    (r"\bextract\s*\(\s*\$_(GET|POST|REQUEST|COOKIE)|\bparse_str\s*\(\s*[^,)]+\)", "request variables imported into scope", "CWE-621"),
    (r"(?i)\b(md5|sha1|hash|crypt)\s*\([^)]*\)\s*==(?!=)|==\s*\$\w*(hash|token)\b", "loose == comparison of hashes (PHP type juggling)", "CWE-697"),
    (r"\bsprintf\s*\(\s*[\"'](SELECT|INSERT|UPDATE|DELETE)\b", "SQL built with sprintf", "CWE-89"),
    (r"\.(findOne|find|findOneAndUpdate|updateOne|deleteOne|count(Documents)?)\s*\(\s*\{[^}]*\breq\.(body|query|params)\.", "NoSQL query object from request (operator injection like {$ne:null})", "CWE-943"),
    (r"\.(query\.get|get_or_404|findById|findByPk|find_by_id|find|objects\.get)\s*\(\s*(request\.(args|form|json|values)|req\.(params|query|body)|params\[)", "object fetched by client-supplied id (ownership check?)", "CWE-639"),
    (r"\w+\[\s*\w+\[[^\]]+\]\s*\]\s*=(?!=)", "dynamic nested property assignment (prototype pollution via __proto__?)", "CWE-1321"),
    (r"\bget_unchecked(_mut)?\s*\(|\bunsafe\s*\{[^}]*(from_raw_parts|offset|add)\s*\(", "unchecked access in unsafe block", "CWE-125"),
    (r"\b(strcpy|strcat|sprintf|vsprintf|gets)\s*\(", "unbounded copy into buffer", "CWE-787"),
    (r"\bscanf\s*\(\s*\"[^\"]*%s", "scanf %s without width", "CWE-787"),
    (r"(?<![.\w])(memcpy|memmove|strncpy|read|recv)\s*\(", "memory copy / read with length", "CWE-787"),
    (r"\b(malloc|calloc|realloc|alloca)\s*\([^)]*[*+]", "arithmetic in allocation size", "CWE-190"),
    (r"\bfree\s*\(", "free (check use-after-free / double free)", "CWE-416"),
    (r"(?<![.\w])printf\s*\(\s*[a-zA-Z_][\w>.-]*\s*[,)]|\b(fprintf|syslog)\s*\(\s*\w+\s*,\s*[a-zA-Z_][\w>.-]*\s*[,)]", "non-literal format string", "CWE-134"),
    (r"\b(access|stat)\s*\(", "check before use (TOCTOU)", "CWE-367"),
    (r"\b(system|popen|execl|execlp|execvp|shell_exec|passthru|proc_open)\s*\(", "shell command execution", "CWE-78"),
    (r"\bos\.(system|popen)\s*\(|shell\s*=\s*True|child_process|\bexecSync\s*\(|\bexec\s*\(\s*['\"`]", "shell command execution", "CWE-78"),
    (r"Runtime\.getRuntime\(\)\.exec|exec\.Command\s*\(|ProcessBuilder\s*\(", "process execution", "CWE-78"),
    (r"\b(execFile|spawn|execFileSync|spawnSync)\s*\(|subprocess\.(run|call|Popen|check_output|check_call)\s*\(\s*\[", "process started with an argument list (option / argument injection?)", "CWE-88"),
    (r"\b(include|require)(_once)?\b[^;]*\$", "dynamic file include", "CWE-98"),
    (r"\becho\b[^;]*\.\s*\$|\bprint\b[^;]*\.\s*\$|getWriter\(\)\.(print|println|write)\s*\([^;]*\+|\.(send|write)\s*\(\s*[\"'`]<[^;]*(\+|\$\{)", "HTML built from strings", "CWE-79"),
    (r"new\s+RegExp\s*\(|re\.compile\s*\(\s*(request|req|user|q\b)|Pattern\.compile\s*\(\s*\w", "regex built at runtime (ReDoS / regex injection?)", "CWE-1333"),
    (r"jwt\.decode\s*\(|algorithms\s*=\s*\[\s*[a-z_]+\[|verify_signature|alg[\"']?\s*[:=]\s*[\"']none", "JWT verification", "CWE-347"),
    (r"(?<![.\w])(eval|exec|compile)\s*\(|\b(instance_eval|class_eval|module_eval)\b|new\s+Function\s*\(|vm\.run", "dynamic code evaluation", "CWE-94"),
    (r"render_template_string|Template\s*\(|\.from_string\s*\(|\bnew\s+Function\s*\(|\b(ejs|pug|handlebars|Handlebars|nunjucks)\.(render|compile)\s*\(\s*[^'\"]", "template built at runtime (user text becomes template code?)", "CWE-1336"),
    (r"\btempfile\.mktemp\s*\(|\b(mktemp|tmpnam|tempnam)\s*\(|File\.createTempFile\s*\(|open\s*\(\s*[\"']/tmp/[^\"']*[\"']\s*,\s*[\"']w", "predictable / racy temporary file", "CWE-377"),
    (r"(SELECT|INSERT|UPDATE|DELETE|ORDER BY)\b[^\n]*([\"']\s*\+\s*[\w(]|[\w)]\s*\+\s*[\"']|[\"']\s*%\s*[\w(]|\$\{|[\"']\s*\.\s*\$|\.format\(|%s[^\n]*sprintf|sprintf\s*\()|\bf[\"'][^\"']*(SELECT|INSERT|UPDATE|DELETE)\b[^\"']*\{", "SQL built from strings", "CWE-89"),
    (r"\.(execute|query|raw|executeQuery|exec)\s*\(\s*(f[\"']|[\"'][^\"']*[\"']\s*(\+|%)|`)", "query built from strings", "CWE-89"),
    (r"innerHTML|outerHTML|document\.write|dangerouslySetInnerHTML|v-html|\|\s*safe\b|Markup\(", "raw HTML sink", "CWE-79"),
    (r"\b(open|send_file|sendFile|readFile|readFileSync|fopen|File|FileInputStream)\s*\(|os\.(Open|OpenFile|ReadFile|Create|Remove)\s*\(|ioutil\.ReadFile|http\.ServeFile|filepath\.Join\s*\(", "file path operation", "CWE-22"),
    (r"extractall\s*\(|ZipEntry|getName\(\)", "archive extraction", "CWE-22"),
    (r"requests\.(get|post)|urlopen\s*\(|\bfetch\s*\(|axios\.|http\.get\(|http\.(Get|Post)\s*\(|HttpClient|curl_exec", "outbound request", "CWE-918"),
    (r"pickle\.loads?|yaml\.load\s*\((?![^)]*SafeLoader)|unserialize\s*\(|readObject\s*\(|marshal\.loads|torch\.load", "native deserialization", "CWE-502"),
    (r"resolve_entities\s*=\s*True|LIBXML_NOENT|\.newDocumentBuilder\(\)\.parse|builder\.parse\s*\(|DocumentBuilderFactory\.newInstance|SAXParserFactory|xml\.dom\.minidom|xml\.sax", "XML parser", "CWE-611"),
    (r"(?i)(password|passwd|secret|api_?key|token)\s*[:=]\s*[\"'][^\"']{4,}[\"']", "hard-coded secret", "CWE-798"),
    (r"\bhashlib\.(md5|sha1)\b|\bMD5\b|\bDES\b|MODE_ECB|RC4", "weak crypto", "CWE-327"),
    (r"\brandom\.(randint|random|choice)|Math\.random|\brand\s*\(\)|java\.util\.Random", "non-cryptographic random", "CWE-338"),
    (r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|verify_signature\"?\s*:\s*False", "TLS / signature verification disabled", "CWE-295"),
    (r"\bredirect\s*\(", "redirect", "CWE-601"),
    (r"__proto__|Object\.assign\s*\(|\.merge\s*\(|setattr\s*\(|\*\*request\.", "mass assignment / prototype pollution", "CWE-915"),
    (r"for\s*\(\s*(const|let|var)\s+\w+\s+in\b", "recursive key copy (prototype pollution?)", "CWE-1321"),
    (r"findById\s*\(\s*req\.|\.get\s*\(\s*\w*_?id\s*\)|params\[?['\"]?id", "object fetched by user-supplied id (IDOR?)", "CWE-639"),
    (r"\.save\s*\(|move_uploaded_file", "file upload save", "CWE-434"),
    (r"debug\s*=\s*True", "debug mode", "CWE-489"),
]
SINK_RE = [(re.compile(p), why, cwe) for p, why, cwe in SINKS]


def provably_safe(cwe: str, code: str, lines: list[str], n: int) -> bool:
    """Cheap deterministic filter for C patterns that are safe by construction,
    so the small LLM is not asked about them (fewer false positives)."""
    if cwe == "CWE-1321":
        ctx = "\n".join(lines[max(0, n - 12):n + 2])
        if re.search(r"__proto__|constructor|prototype|hasOwnProperty|hasOwn\(|Object\.create\(\s*null|new Map\(", ctx):
            return True
    if cwe == "CWE-208" and re.search(r"(==|===|!=|!==)\s*(null|nil|None|undefined|\"\"|''|0)\b", code) and \
            not re.search(r"(==|===|!=|!==|Equals\(|equals\()\s*_?[\w.]*(key|token|secret|sig|hmac|digest|mac|expected)", code.split("&&")[-1].split("||")[-1], re.I):
        return True
    if cwe in ("CWE-89", "CWE-78", "CWE-88", "CWE-77"):
        # every variable in the sink was allow-listed / regex-validated just before
        ctx = "\n".join(lines[max(0, n - 10):n - 1])
        vars_ = set(re.findall(r"\b([a-z_]\w*)\b", re.sub(r"[\"'`][^\"'`]*[\"'`]", "", code))) - {"const", "let", "var", "return", "text", "sql", "query", "new", "await", "err", "res", "req", "stdout", "execFile", "spawn", "exec", "if", "true", "false", "null"}
        checked = {v for v in vars_ if re.search(rf"\.has\(\s*\w+\s*\)\s*\?\s*{v}\b|{v}\s*=\s*\w+\.has\(|\b{v}\s+(not\s+)?in\s+[A-Z_]+|/\^[^/]*\$/\.test\(\s*{v}\s*\)|fullmatch\([^)]*{v}\)|{v}\.matches\(\s*\"\^", ctx)}
        if checked and all(v in checked for v in vars_):
            return True
    if cwe == "CWE-918" and re.search(r"(->|stmt\.|cursor\.|cur\.|result\.)fetch\w*\s*\(", code):
        return True   # database fetch, not an HTTP request
    if cwe == "CWE-193":
        m = re.search(r">\s*([A-Z_][A-Z0-9_]*)\s*\)", code)
        if not (m and re.search(rf"\[\s*{m.group(1)}\s*\]", "\n".join(lines))):
            return True   # constant is not an array size
    if cwe == "CWE-1284" and re.search(r"(?i)(quantity|qty|amount|count|price|units)\s*(<=?|>=?)\s*[01]\b|@(Positive|Min|DecimalMin)|require\(\s*\w+\.(quantity|qty|amount)", "\n".join(lines)):
        return True
    if cwe == "CWE-601" and re.search(r"(HasPrefix|startsWith|startswith|start_with\?)\s*\(\s*(\w+\s*,\s*)?[\"']//[\"']", "\n".join(lines[max(0, n - 2):n + 2])):
        return True   # leading '/' check that also rejects '//' (protocol-relative)
    if cwe == "CWE-918" and re.search(r"\bfetch\s*\(\s*[`\"']/(?!/)", code):
        return True   # same-origin relative URL
    if cwe == "CWE-601" and re.search(r"Location:\s*[^'\"$]*['\"]\s*\)", code) and not re.search(r"Location:[^)]*['\"]\s*(\.|\+)", code):
        return True   # Location header with a literal target
    if cwe in ("CWE-639", "CWE-862") and re.search(r"current_user\.\w+\.(find|where|find_by)|\bcurrentUser\.\w+\.find|request\.user\.\w+\.(get|filter)|owner\s*=\s*request\.user", code):
        return True   # lookup scoped to the authenticated user
    if cwe == "CWE-943" and "req." in code and not re.search(r"req\.(body|query)", code):
        return True   # Express path params are always strings: no operator injection
    if cwe == "CWE-639" and re.search(r"(?i)(user_?id|owner_?id|userID|ownerID)\b", code):
        return True   # query already constrained by the user
    if cwe == "CWE-639" and re.search(r"(repo|Repo|repository|Repository|dao|Dao)\w*\.(findById|getById|findOne|getOne|get)\s*\(|\.(findById|getById|findByIdOrNull)\s*\(", code):
        ctx = "\n".join(lines[n - 1:n + 5])
        if re.search(r"(?i)owner|user\.get\w*Id\(\)|getUserId|userId\s*[!=]=|\.equals\(\s*user|forbidden|403|AccessDenied", ctx) or \
           not re.search(r"@(Get|Put|Delete|Patch|Post)Mapping|@(app|router)\.|\b(app|router)\.(get|put|delete|patch)|HttpGet|HttpPut|HttpDelete", "\n".join(lines[max(0, n - 4):n])):
            return True   # ownership checked, or not directly in a route handler
    if cwe in ("CWE-78", "CWE-77") and re.search(r"ProcessBuilder|execFile|spawn|Command::new|exec\.Command", code) and \
       re.search(r"listOf\(|List\.of\(|Arrays\.asList\(|\[\s*[\"']", "\n".join(lines[n - 1:n + 2])) and \
       not re.search(r"[\"'](sh|bash|cmd(\.exe)?|powershell|/bin/sh)[\"']|[\"']-c[\"']|shell\s*:\s*true", "\n".join(lines[n - 1:n + 2])):
        return True   # argument vector, no shell: no command injection (argument injection is CWE-88)
    if cwe == "CWE-22" and re.search(r"(newJobId|uuid|UUID|randomUUID|uuid4|token_hex|token_urlsafe|nanoid)\w*\s*\(", code):
        return True   # file name generated by the server
    if cwe == "CWE-639" and re.search(r"\.(Find|Get|Load|Fetch)\w*\(\s*(r\.Context\(\)|ctx|c\.Request\.Context\(\))", code):
        if re.search(r"(?i)owner|user_?id\b|userID|currentUser|forbidden|403", "\n".join(lines[n - 1:n + 6])):
            return True   # ownership checked right after the lookup
    if cwe == "CWE-601" and re.search(r"redirect\s*\(\s*(url_for|reverse|route)\s*\(\s*[\"']", code):
        return True   # redirect to an internal named route
    if cwe in ("CWE-1336", "CWE-94") and re.search(r"render_template_string\s*\(\s*[\"'][^\"']*[\"']\s*[,)]", code) and not re.search(r"render_template_string\s*\(\s*f[\"']", code):
        return True   # constant template text
    if cwe in ("CWE-22", "CWE-23") and re.search(r"\b(ps|stmt|statement|pstmt)\.set(String|Int|Long|Object)\s*\(", code):
        return True   # SQL parameter binding, no file access
    if cwe in ("CWE-416", "CWE-415") and re.search(r"\bfree\s*\(\s*\w+\s*\)\s*;\s*return\b", code):
        return True   # freed right before returning
    if cwe in ("CWE-22", "CWE-23", "CWE-73") and re.search(r"BytesIO|StringIO|secure_filename\s*\(", code):
        return True   # in-memory buffer / sanitised file name
    if cwe in ("CWE-78", "CWE-77") and re.search(r"ProcessBuilder\s*\(\s*\w+\s*\+\s*\w+\s*\)", code) and re.search(r"require\s*\(\s*\w+\.matches|\.matches\(", "\n".join(lines[max(0, n - 4):n])):
        return True   # argument list + validated value, no shell
    if cwe == "CWE-918" and not re.search(r"(?i)https?:|url|uri|fetch|get\(|post\(|request|open\(|curl|http", code):
        return True   # no network call on this line
    if cwe == "CWE-79" and re.search(r"\$\{", code) and not re.search(r"\$\{(?!\s*(escape\w*|esc\w*|sanitize\w*|encode\w*|title|\w*[Ee]scaped\w*)\b)", code):
        return True   # every interpolation escaped
    if cwe == "CWE-601" and re.search(r"\.(has|includes|contains)\s*\(\s*[\w.\[\]'\"]+\s*\)\s*\?", code):
        return True   # allow-listed target
    if cwe in ("CWE-22", "CWE-23") and not re.search(r"(?i)path|file|open|read|write|dir|join|fs\.|File", code):
        return True   # no file-system operation on this line
    if cwe == "CWE-89":
        mm = re.findall(r"(?i)(?:order\s+by|group\s+by|limit|offset)\s+\$(\w+)(?:\s+\$(\w+))?", code)
        if mm:
            prev = "\n".join(lines[max(0, n - 12):n - 1])
            names = [x for t in mm for x in t if x]
            if names and all(re.search(r"\$" + v + r"\s*=\s*(self::|static::)?[A-Z_]+\[|\$" + v + r"\s*=\s*\$\w*(?i:allow|valid|map|whitelist|permitted|sort)\w*\[|\$" + v + r"\s*=[^;\n]*\?\s*['\"][\w ]*['\"]\s*:\s*['\"]|in_array\s*\(\s*\$" + v, prev) for v in names):
                return True   # every SQL fragment comes from an allow-list
    if cwe == "CWE-639" and re.search(r"(?i)WHERE\s+id\s*=", code) and not re.search(r"\b(req|body|input|payload|dto|params)\.\w+|params\[", code):
        prev = "\n".join(lines[max(0, n - 4):n])
        if re.search(r"(?i)user_id|owner|uid\b", code) or not re.search(r"(?i)current_user|\buid\b|request\.user|@(app|router)\.(get|put|delete|patch)", prev):
            return True   # already scoped, or not a request handler
    if cwe == "CWE-79" and re.search(r"setContentType\s*\(\s*\"(text/plain|application/json)", "\n".join(lines[max(0, n - 4):n])):
        return True   # non-HTML response
    if cwe == "CWE-862" and re.search(r"[\"']/admin", code):
        ctx = "\n".join(lines[max(0, n - 3):n + 4])
        if re.search(r"(?i)role|is_?admin|admin_required|require_?admin|admin_?only|(?<!un)authoriz|hasRole|Forbidden|403|@Secured|@RolesAllowed|PreAuthorize|staff_member_required|superuser", ctx):
            return True   # role checked
    if cwe == "CWE-840" and re.search(r"(?i)(amount|quantity|qty|units)\s*(<=|<)\s*0|(amount|quantity|qty|units)\s*>\s*0|@Positive|@Min|require\s*\(\s*\w+\.(amount|quantity)\s*>", "\n".join(lines[max(0, n - 15):n + 2])):
        return True   # positivity checked
    if cwe == "CWE-639" and re.search(r"where\s*:\s*\{\s*id\s*:", code) and re.search(r"(?i)owner|user_?id|authorId|tenantId", code):
        return True   # scoped to the owner
    if cwe == "CWE-89" and re.search(r"\bprepare\s*\(\s*['\"][^'\"$]*\?[^'\"$]*['\"]\s*\)", code):
        return True   # constant prepared statement with placeholders
    if cwe == "CWE-88" and re.search(r"execFile|spawn", code):
        tested = re.findall(r"\.(?:test|matches|fullmatch)\s*\(\s*([\w.]+)\s*\)", "\n".join(lines[max(0, n - 5):n]))
        used = re.findall(r"\b(?:req|request)\.\w+\.\w+|\b[a-z_]\w*\b", code.split("[", 1)[-1])
        if tested and not re.search(r"\b(req|request)\.", code) and any(t.split(".")[-1] in used for t in tested):
            return True   # the argument was validated by a strict pattern before use
    if cwe == "CWE-367" and re.search(r"StartsWith|startsWith|starts_with|NotFound|404", code):
        return True   # existence check is only a containment/404 guard, not a security decision
    if cwe == "CWE-89":
        cat = re.findall(r"['\"]\s*\+\s*(\w+)\s*\+", code)
        prev = "\n".join(lines[max(0, n - 6):n - 1])
        if cat and all(re.search(rf"\b{v}\s*=\s*[A-Z_]+\.(getOrDefault|get)\s*\(", prev) for v in cat):
            return True   # column taken from an allow-list map
    if cwe == "CWE-601" and re.search(r"\.(test|matches)\s*\(\s*\w+\s*\)\s*\?", code):
        return True   # validated by a strict pattern
    if cwe == "CWE-88" and re.search(r"execFile|spawn", code) and \
       re.search(r"startsWith\s*\(|starts_with|\.test\s*\(", "\n".join(lines[max(0, n - 6):n])) and not re.search(r"\b(req|request)\.", code):
        return True   # path contained / name validated before use
    if cwe == "CWE-918":
        am = re.search(r"(?:fetch|get|post|Get|Post|request)\s*\(\s*(\w+)", code)
        if am:
            v = am.group(1)
            whole = "\n".join(lines)
            if re.search(rf"\b{v}\s*=\s*(check|validate|verify|safe|allowed|ensure)\w*\s*\(", whole) and \
               re.search(r"\.(has|includes|contains)\s*\(\s*\w+\.host(name)?\s*\)", whole):
                return True   # target passed through a host allow-list check
    if cwe == "CWE-129":
        m = re.search(r"\[\s*(\w+)\s*\(", code)
        if m and re.search(r"\b(unsigned(\s+(int|long|char))?|size_t|uint\d*_t)\s+\*?" + re.escape(m.group(1)) + r"\s*\(", "\n".join(lines)):
            return True   # unsigned result: % N is always in range
    if cwe == "CWE-347" and re.search(r"jwt\.Parse", code):
        ctx = "\n".join(lines[n - 1:n + 4])
        if re.search(r"SigningMethod|WithValidMethods|\.Method\.Alg\(\)", ctx):
            return True   # algorithm is pinned inside the key func
    if cwe == "CWE-1336" and ".format" in code and not re.search(r"request|req\.|form|args|params|input|body|user", "\n".join(lines[max(0, n - 4):n])):
        return True       # template is not user-supplied
    if cwe == "CWE-78" and re.search(r"exec\.Command|execFile|spawn|ProcessBuilder|Process\.Start|subprocess\.", code):
        # every argument is a string literal: nothing from the user reaches the process
        m = re.search(r"\(\s*(.*)\)", code)
        rest = re.sub(r"[\"'`][^\"'`]*[\"'`]|\b(exec\.Command|Output|CombinedOutput|Run|arrayOf|List\.of)\b|shell\s*=\s*False", "", m.group(1)) if m else "x"
        if not re.search(r"[A-Za-z_]", rest):
            return True
    if cwe == "CWE-787":
        # memcpy(dst, src, n) with n = strnlen(src, K) and dst[M], K < M
        m = re.search(r"\bmemcpy\s*\(\s*(\w+)\s*,[^,]+,\s*(\w+)\s*\)", code)
        if m:
            prev = "\n".join(lines[max(0, n - 13):n - 1])
            lim = re.search(rf"\b{m.group(2)}\s*=\s*strnlen\s*\([^,]+,\s*(\d+)\s*\)", prev)
            dec = re.search(rf"\b{m.group(1)}\s*\[\s*(\d+)\s*\]", prev)
            if lim and dec and int(lim.group(1)) < int(dec.group(1)):
                return True
    if cwe == "CWE-601":
        if re.search(r"redirect\s*\(\s*[\"'][^\"']*[\"']\s*\)", code):
            return True
        if re.search(r"\.origin\s*[!=]==?|\.host(name)?\s*[!=]==?|url_has_allowed_host_and_scheme|is_safe_url", "\n".join(lines[max(0, n - 4):n])):
            return True
    if cwe == "CWE-787":
        m = re.search(r"\bmemcpy\s*\(\s*(\w+)\s*,[^,]+,\s*(\w+)\s*\)", code)
        if m:
            prev = "\n".join(lines[max(0, n - 13):n - 1])
            chk = re.search(rf"if\s*\([^)]*\b{m.group(2)}\s*>\s*(\d+)[^)]*\)\s*\n?\s*return", prev)
            dec = re.search(rf"\b{m.group(1)}\s*\[\s*(\d+)\s*\]", prev)
            if chk and dec and int(chk.group(1)) <= int(dec.group(1)):
                return True
    if cwe == "CWE-190":
        # calloc(n, size) checks n*size itself; "sizeof *p" is a dereference, not a multiplication
        stripped = re.sub(r"sizeof\s*\(?\s*\*?\s*[\w.>-]+\s*\)?", "S", code)
        m = re.search(r"\b(malloc|calloc|realloc|alloca|ALLOCA)\s*\((.*)\)", stripped)
        if m and re.fullmatch(r"[\s\d()+*S,-]*", m.group(2)):
            return True   # size made only of literals and sizeof: computed at compile time
        prod = re.match(r"\s*(?:u?int(?:8|16|32)?_t|unsigned(?:\s+int)?|int|long)\s+(\w+)\s*=\s*[^;]*\*", stripped)
        if prod:
            # a product stored in a fixed-width int is only dangerous if it later sizes an allocation / copy
            v = prod.group(1)
            after = "\n".join(lines[n:n + 15])
            return not (re.search(rf"(malloc|realloc|alloca|new\s+\w+\[|memcpy|fread|read)\s*\([^;]*\b{v}\b", after) or
                        re.search(rf"\b(len|size|length|avail|remaining)\w*\b[^;\n]*[<>]=?\s*{v}\b|\b{v}\s*[<>]=?\s*[^;\n]*\b(len|size|length)", after))
        if re.search(r"\bcalloc\s*\(\s*[\w.>-]+\s*,\s*S\s*\)", stripped) or not re.search(r"(malloc|calloc|realloc|alloca)\s*\([^)]*[*+]", stripped):
            return True
    if cwe == "CWE-434" and re.search(r"\.save\s*\(", code):
        # .save() is only an upload sink when a file object is involved
        if not re.search(r"(?i)files?\b|upload|multipart|\bblob\b", "\n".join(lines[max(0, n - 6):n])):
            return True
    if cwe == "CWE-601":
        prev = "\n".join(lines[max(0, n - 4):n - 1])
        if re.search(r"startsWith\(\s*[\"']//|startswith\(\s*[\"']//|\[1\]\s*(===?|!==?)\s*[\"']/", prev):
            return True
    if cwe == "CWE-787":
        # memcpy(dst, src, <expr of N>) where dst = calloc(N, ...)/malloc(N*...) and N was bounded by an if-return
        m = re.search(r"\bmemcpy\s*\(\s*(\w+)\s*,[^,]+,\s*([^;]+)\)\s*;", code)
        if m:
            prev = "\n".join(lines[max(0, n - 13):n - 1])
            for v in set(re.findall(r"\b([a-z_]\w*)\b", m.group(2))) - {"sizeof", "size_t", "uint32_t", "int"}:
                alloc = re.search(rf"\b{m.group(1)}\s*=\s*(calloc\s*\(\s*{v}\b|malloc\s*\([^;]*\b{v}\b)", prev)
                bound = re.search(rf"if\s*\([^\n]*\b{v}\s*>", prev)
                if alloc and bound:
                    return True
    if cwe == "CWE-943":
        # every request value is cast to a primitive -> operator objects like {$ne:null} are impossible
        refs = re.findall(r"(\w*\(?)\s*req\.(?:body|query|params)\.\w+", code)
        return bool(refs) and all(r.rstrip("(") in ("String", "Number", "parseInt", "parseFloat", "Boolean") and r.endswith("(") for r in refs)
    if cwe == "CWE-787":
        # strcpy(dst, "literal") / strcat(dst, "literal")
        if re.search(r"\b(strcpy|strcat)\s*\(\s*[^,]+,\s*\"[^\"]*\"\s*\)", code):
            return True
        # recv(fd, buf, sizeof buf, ...) / memcpy(dst, src, sizeof dst) / read(fd, buf, sizeof(buf))
        m = re.search(r"\b(recv|read|memcpy|memmove|strncpy)\s*\(([^;]*)\)", code)
        if m:
            args = [a.strip() for a in m.group(2).split(",")]
            dst = args[1] if m.group(1) in ("recv", "read") else args[0]
            size = args[2] if len(args) > 2 else ""
            if dst and re.fullmatch(rf"sizeof\s*\(?\s*\*?{re.escape(dst.lstrip('&'))}\s*\)?(\s*-\s*1)?", size):
                return True
            # memcpy(dst, src, n) where dst = malloc(n...) and n was range-checked just before
            if m.group(1) in ("memcpy", "memmove") and dst and re.fullmatch(r"\w+", size):
                prev = lines[max(0, n - 13):n - 1]
                alloc = any(re.search(rf"\b{re.escape(dst)}\s*=\s*\(?[\w\s*]*\)?\s*(malloc|calloc)\s*\([^;]*\b{size}\b", l) for l in prev)
                checked = any(re.search(rf"\bif\b.*\b{size}\s*(>|>=)", l) for l in prev)
                if alloc and checked:
                    return True
    if cwe == "CWE-88":
        # "--" ends option parsing; an argument list made only of literals cannot inject options
        if re.search(r"[\"']--[\"']", code) or not re.search(r"\[[^\]]*\b[a-zA-Z_][\w.\[\]'\"]*\s*[,\]]", re.sub(r"[\"'][^\"']*[\"']", "''", code)):
            return True
    if cwe == "CWE-22":
        if re.search(r"\b(fopen|open|FileInputStream|File|ifstream)\s*\(\s*[A-Z_][A-Z0-9_]*\s*[,)]", code):
            return True   # path is a compile-time constant
        # every path argument is a string literal: open("/etc/app/key.pem")
        m = re.search(r"\b(open|fopen|File|readFile|readFileSync|os\.Open)\s*\(\s*([\"'][^\"']*[\"'])\s*[,)]", code)
        if m and not re.search(r"[\"']\s*(\+|\.|%)", code[m.end(2) - 1:m.end(2) + 3]):
            return True
        # tarfile extraction filter (py3.12+) rejects absolute paths, '..' and links
        if re.search(r"tar|extract", code) and re.search(r"filter\s*=\s*[\"'](data|tar)[\"']", "\n".join(lines[n - 1:n + 3])):
            return True
        # sanitizer recognised in the 10 lines before the sink: canonicalise + base-dir check
        ctx = "\n".join(lines[max(0, n - 11):n + 3])
        if re.search(r"realpath|\.resolve\(\)|getCanonicalPath|path\.resolve|filepath\.(Clean|Abs)|normpath|path\.normalize|GetFullPath|canonicalize", ctx) and \
           re.search(r"is_relative_to|starts_with|strpos\s*\(|startswith|startsWith|StartsWith|HasPrefix|commonpath|relative_to", ctx):
            return True
    if cwe == "CWE-416":
        m = re.search(r"\bfree\s*\(\s*([\w.>-]+)\s*\)", code)
        if m:
            var = re.escape(m.group(1))
            for later in lines[n:]:
                if re.match(r"^\}", later):          # end of the function
                    break
                if re.search(rf"\b{var}\s*=", later):  # re-assigned: later uses are fine
                    break
                if re.search(rf"\b{var}\b", later):    # used / freed again after free
                    return False
            return True
    return False


IMPORT_RE = re.compile(r"^\s*(import\b|from\s+\S+\s+import\b|#include\b|using\b|package\b|const\s+\{?[\w\s,]+\}?\s*=\s*require\(|(var|let)\s+\w+\s*=\s*require\()")


NUM_FROM_CLIENT = re.compile(
    r"\b(\w+)(?:\s*,\s*_)?\s*(?::=|=)\s*(?:float|int|Decimal|parseInt|parseFloat|Number|intval|floatval|Integer\.parseInt|Double\.parseDouble"
    r"|strconv\.(?:Atoi|ParseFloat|ParseInt))\s*\(\s*[^)]*(request|req\.|\$_(GET|POST|REQUEST)|getParameter|FormValue|Query\(\))")
LEN_SUB = re.compile(r"=\s*\(?\s*([\w.>-]*(?:len|size|length|count|total)\w*)\s*-\s*\w+")


def logic_tools(lines: list[str]) -> list[dict]:
    """Multi-line checks for logic bugs that single-line regex cannot see."""
    hits = []
    for n, line in enumerate(lines, 1):
        # number from the client that is never checked against a lower bound (negative / zero values)
        m = NUM_FROM_CLIENT.search(line)
        if m and not re.search(r"(?i)(^|_)(id|uid|pk|key|page|port)$|Id$", m.group(1)):
            var = re.escape(m.group(1))
            money = re.search(r"(?i)amount|price|qty|quantity|total|discount|balance|credit|fee|cost|points|value", m.group(1))
            rest = lines[n:n + 40]
            lower = re.compile(rf"\b{var}\s*(<=?|>=?)\s*0\b|\b\d+\s*(<=?|>=?)\s*{var}\b|\b0\s*(<=?|>=?)\s*{var}\b|\b{var}\s*<\s*1\b|min\(|max\(|abs\(")
            if not any(lower.search(l) for l in rest):
                use = next((n + 1 + i for i, l in enumerate(rest) if re.search(rf"\bif\b.*\b{var}\b", l)), n)
                sized = re.compile(rf"range\(\s*{var}|\[[^\]]*\b{var}\b|\*\s*{var}\b|\b{var}\s*\*|alloc|bytearray\(\s*{var}|repeat\(\s*{var}|Array\(\s*{var}|make\([^)]*\b{var}\b|new\s+\w+\[\s*{var}|Buffer\.alloc\w*\(\s*{var}")
                if not money and not any(sized.search(l) for l in rest):
                    continue
                hits.append({"line": use, "hint": f"client number '{m.group(1)}' has no lower-bound check (negative / zero value?)",
                             "cwe": "CWE-840" if money else "CWE-1284"})
        # length minus constant without a prior comparison of that length -> unsigned underflow
        m = LEN_SUB.search(line)
        if m and not line.lstrip().startswith(("if", "while", "for")):
            var = re.escape(m.group(1))
            before = lines[max(0, n - 12):n - 1]
            if not any(re.search(rf"{var}\s*[<>]|[<>]=?\s*{var}", l) for l in before):
                hits.append({"line": n, "hint": f"'{m.group(1)}' minus a constant without checking it is large enough (integer underflow?)", "cwe": "CWE-191"})
        # index/length decoded from raw bytes and used without a bounds check
        m = re.search(r"\b(\w+)\s*=\s*[^;=]*\b\w+\[\s*\d+\s*\][^;]*(<<|\|)", line) or \
            re.search(r"\blet\s+(\w+)\s*=\s*u(16|32|64)::from_(be|le)_bytes", line)
        if m:
            var = re.escape(m.group(1))
            rest = lines[n:n + 15]
            checked = any(re.search(rf"\b{var}\s*(<|>|<=|>=)|(<|>|<=|>=)\s*{var}\b|\.get\(\s*{var}|min\(", l) for l in rest)
            use = next((n + 1 + i for i, l in enumerate(rest) if re.search(rf"\[[^\]]*\b{var}\b[^\]]*\]|\(\s*[^)]*\b{var}\b[^)]*\)\s*}}?\s*;?$", l)
                        and not re.search(rf"\b{var}\s*(<|>)", l)), None)
            if use and not checked:
                hits.append({"line": use, "hint": f"'{m.group(1)}' decoded from input bytes, used as index/length without bounds check", "cwe": "CWE-125"})
        # loop bound with <= writing arr[i]: one element too many
        m = re.search(r"for\s*\([^;]*;\s*(\w+)\s*<=\s*([\w>.-]+)\s*;", line)
        if m:
            nxt = " ".join(lines[n:n + 2])
            if re.search(rf"\w\[\s*{m.group(1)}\s*\]\s*=(?!=)", line + nxt):
                hits.append({"line": n, "hint": f"loop runs while {m.group(1)} <= {m.group(2)}: writes one element past the end?", "cwe": "CWE-193"})
        # accumulating snprintf return value: it is the would-be length, not what was written
        m = re.search(r"\b(\w+)\s*\+=\s*snprintf\s*\(\s*\w+\s*\+\s*\1\s*,\s*[^,]*-\s*\1", line)
        if m and not any(re.search(rf"\b{m.group(1)}\s*(>=?|<)", l) for l in lines[n:n + 3]):
            hits.append({"line": n, "hint": f"'{m.group(1)} += snprintf(...)' can pass the buffer size; the next size argument wraps (overflow)", "cwe": "CWE-787"})
        # plain (signed) char used as an array index: bytes >= 0x80 give a negative index
        m = re.search(r"^\s*char\s+(\w+)\s*=", line)
        if m:
            for i, l in enumerate(lines[n:n + 6]):
                if re.search(rf"\w\[\s*{m.group(1)}\s*\]", l):
                    hits.append({"line": n + 1 + i, "hint": f"signed char '{m.group(1)}' used as array index (negative for bytes >= 0x80)", "cwe": "CWE-125"})
                    break
        # list walk that frees the current node, then reads node->next in the loop header
        m = re.search(r"for\s*\([^;]*;\s*(\w+)\s*;\s*\1\s*=\s*\1\s*->\s*next\s*\)", line)
        if m:
            var = re.escape(m.group(1))
            for i, l in enumerate(lines[n:n + 12]):
                if l.strip().startswith("}") and not l.startswith(line[:len(line) - len(line.lstrip())] + " "):
                    break
                if re.search(rf"\b(free|\w*(drop|remove|destroy|delete|release|close)\w*)\s*\(\s*{var}\s*\)", l):
                    hits.append({"line": n + 1 + i, "hint": f"'{m.group(1)}' may be freed inside the loop, then '{m.group(1)}->next' is read (use after free)", "cwe": "CWE-416"})
                    break
    # sibling handlers: one checks ownership, another fetches by id and modifies without a check
    owner_chk = re.compile(r"(?i)owner\w*\s*(!=|==|!==|===)|(!=|==|!==|===)\s*\w*\.?owner|abort\(\s*403|status\(\s*403|Forbidden|PermissionDenied|authorize|can\?|policy")
    fetch = re.compile(r"get_or_404|\.query\.get\(|findById|findByPk|objects\.get\(|\.find\(|Find\(|First\(")
    mutate = re.compile(r"\.(save|delete|destroy|update|remove)\s*\(|session\.(delete|commit)|\.\w+\s*=\s*(request|req)\.")
    blocks, cur = [], None
    for i, l in enumerate(lines, 1):
        if re.match(r"\s*(@\w[\w.]*\.(route|get|post|put|patch|delete)|@(Get|Post|Put|Patch|Delete)Mapping|(app|router)\.(get|post|put|patch|delete)\s*\()", l):
            cur = [i, []]
            blocks.append(cur)
        if cur:
            cur[1].append(l)
    if any(owner_chk.search("\n".join(b)) for _, b in blocks):
        for start, body in blocks:
            text = "\n".join(body[:25])
            if fetch.search(text) and mutate.search(text) and not owner_chk.search(text):
                ln = start + next((k for k, l in enumerate(body) if fetch.search(l)), 0)
                hits.append({"line": ln, "hint": "handler fetches an object by id and modifies it without the ownership check sibling handlers do", "cwe": "CWE-862"})
    # check-then-act on shared state without a lock (race / double spend)
    for i, l in enumerate(lines, 1):
        m = re.search(r"\bif\b[^\n]*?\b([\w.\[\]\"']+\.(?:[Bb]alance|[Ss]tock|[Qq]uantity|[Cc]redits?|[Cc]ount|[Rr]emaining|[Aa]vailable))\s*(<|<=|>=|>)", l)
        if not m:
            continue
        field = re.escape(m.group(1))
        body = lines[i:i + 8]
        act = next((i + 1 + k for k, x in enumerate(body) if re.search(rf"{field}\s*(-=|\+=|=\s*{field}\s*[-+])", x)), None)
        func = "\n".join(lines[max(0, i - 15):i + 8])
        if act and not re.search(r"Lock\(\)|\block\b|synchronized|with\s+\w*lock|Mutex|atomic|FOR UPDATE|select_for_update|transaction|BEGIN", func):
            hits.append({"line": act, "hint": f"check-then-update of {m.group(1)} without a lock/transaction (race: double spend)", "cwe": "CWE-362"})
    # cross-function use after free: f(x) frees its argument, caller keeps using x
    freeing, params = set(), {}
    fn_re = re.compile(r"^[\w\s\*]*?\b(\w+)\s*\(([^)]*)\)\s*\{?\s*$")
    cur_fn = None
    for l in lines:
        m = fn_re.match(l)
        if m and not l.startswith((" ", "\t")) and m.group(1) not in ("if", "for", "while", "switch", "return"):
            cur_fn = m.group(1)
            params[cur_fn] = [a.split()[-1].lstrip("*") for a in m.group(2).split(",") if a.strip() and a.strip() != "void"]
            continue
        if cur_fn and params.get(cur_fn):
            fm = re.search(r"\bfree\s*\(\s*(\w+)\s*\)", l)
            if fm and fm.group(1) == params[cur_fn][0]:
                freeing.add(cur_fn)
    for _ in range(2):   # functions that call a freeing function on their first argument also free it
        cur_fn = None
        for l in lines:
            m = fn_re.match(l)
            if m and not l.startswith((" ", "\t")):
                cur_fn = m.group(1)
                continue
            if cur_fn and params.get(cur_fn):
                for f in list(freeing):
                    if re.search(rf"\b{f}\s*\(\s*{params[cur_fn][0]}\s*[,)]", l):
                        freeing.add(cur_fn)
    for i, l in enumerate(lines, 1):
        for f in freeing:
            m = re.search(rf"\b{f}\s*\(\s*(\w+)\s*[,)]", l)
            if not m or fn_re.match(l):
                continue
            var = m.group(1)
            for k, later in enumerate(lines[i:i + 8]):
                if re.search(rf"\b{var}\s*=(?!=)", later) or later.strip().startswith("}"):
                    break
                if re.search(rf"\b{var}\s*->", later):
                    hits.append({"line": i + 1 + k, "hint": f"'{var}' may already be freed by {f}() (called on line {i}) and is used afterwards", "cwe": "CWE-416"})
                    break
    # routes: some sensitive routes carry an auth middleware, others with the same prefix do not
    anyroute = re.compile(r"\.(?:get|post|put|delete|patch|Get|Post|Put|Delete|Patch)\s*\(\s*[\"'](/[^\"']*)[\"']\s*,\s*(\w+)\s*,")
    guarded_any = any(re.search(r"(?i)auth|require|protect|guard|login|ensure|verify|session|user", m.group(2))
                      for m in map(anyroute.search, lines) if m)
    route = re.compile(r"\.(?:Get|Post|Put|Delete|Patch|get|post|put|delete|patch|route|HandleFunc|Handle)\s*\(\s*[\"'](/(?:admin|internal|manage|api/admin)[^\"']*)[\"']")
    guarded = re.compile(r"(?i)auth|admin\w*\(|require|protect|guard|login_required|isAdmin|With\(|ensure|verify")
    rlines = [(i + 1, l) for i, l in enumerate(lines) if route.search(l)]
    if guarded_any or any(guarded.search(l.split(route.search(l).group(1))[0] + l[route.search(l).end():]) for _, l in rlines):
        for ln, l in rlines:
            m = route.search(l)
            if not guarded.search(l[:m.start()] + l[m.end():]):
                hits.append({"line": ln, "hint": f"route {m.group(1)} has no auth middleware while sibling routes do", "cwe": "CWE-306"})
    return hits


def recon(lines: list[str]) -> list[dict]:
    hits = logic_tools(lines)
    for n, line in enumerate(lines, 1):
        if IMPORT_RE.match(line):
            continue
        code = line.split("//")[0] if not line.lstrip().startswith(("#!", "#", "*", "/*")) else ""
        seen = set()
        for rx, why, cwe in SINK_RE:
            if cwe not in seen and rx.search(code) and not provably_safe(cwe, code, lines, n):
                seen.add(cwe)
                hits.append({"line": n, "hint": why, "cwe": cwe})
    return hits


# ----------------------------------------------------------------- taint-source tool
SOURCES = re.compile(
    r"request\.(args|form|json|data|files|values|cookies|headers|get_json)|req\.(query|body|params|cookies|headers)"
    r"|\$_(GET|POST|REQUEST|COOKIE|FILES|SERVER)|getParameter\(|sys\.argv|\bargv\[|input\(|\brecv\s*\(|\bread\s*\("
    r"|fgets\s*\(|getenv\s*\(|os\.environ|stdin|socket|@app\.(route|get|post|put|patch|delete)|app\.(get|post|put|patch|delete)\("
    r"|router\.|getInputStream\(|getReader\(|getHeader\(|getCookies\(|getQueryString\(|@RequestParam|@RequestBody|@PathVariable"
    r"|r\.URL\.Query\(|r\.FormValue\(|r\.PostFormValue\(|r\.Body|c\.(Query|Param|PostForm)\(|readObject\(|accept\(\)"
    r"|\bfread\s*\(|\bpkt\b|\bpacket\b|request\.files|upload|Request\.(Body|Query|Form|Cookies)|\bparams\[|cookies\[|UploadFile")


def taint_sources(lines: list[str]) -> list[str]:
    return [f"line {n}: {l.strip()[:100]}" for n, l in enumerate(lines, 1) if SOURCES.search(l)][:15]


def kb_for(cwe: str, query: str, chunks, vectors, k: int) -> list[dict]:
    """RAG lookup: the safe-vs-vulnerable checklist for this CWE first (concrete contrast is
    what a small model needs to say "safe"), then the class description, then neighbours."""
    matches = [c for c in chunks if cwe in c["cwe"]]
    checklist = [c for c in matches if "safe vs vulnerable" in c["heading"].lower()][:1]
    exact = checklist + [c for c in matches if c not in checklist][:1]
    near = [r for r in retrieve(query, chunks, vectors, k=k + 1) if r not in exact]
    return (exact + near)[:k]


# ----------------------------------------------------------------- prompts
CHECK_SYS = """You are a senior application security auditor. You are given a code excerpt, one SUSPECT LINE flagged by a
static tool, the attacker-controlled input sources of the file, and reference patterns from a vulnerability knowledge base.
Decide if the SUSPECT LINE is really exploitable.
- attacker_controlled: true if data from a request, socket, packet, argv, file or user reaches the suspect line
  (directly or through variables). Data read from a network packet or request is ALWAYS attacker controlled.
- safe_pattern: true ONLY if the code uses a safe pattern for exactly this sink (parameterized query, argument list
  without shell, bounds check against the buffer size, realpath + base directory check, json instead of pickle...).
- Copying a string LITERAL (e.g. strcpy(x, "default")) that fits in the destination is safe: attacker_controlled=false.
- free() is NOT a bug by itself. It is vulnerable only if the same pointer is used or freed again AFTER the free
  on some path shown in the code. If nothing uses it afterwards, vulnerable=false.
- vulnerable = attacker_controlled AND NOT safe_pattern.
- EXCEPTION: hard-coded secrets, weak/fast password hashing, broken crypto modes, fixed IVs, non-cryptographic random
  for tokens/ids, insecure temp files and disabled TLS checks are vulnerabilities WITHOUT attacker input.
  For these, vulnerable = NOT safe_pattern (safe_pattern only if it is clearly a test/dummy value or not security-relevant).
Answer ONLY with JSON:
{"reasoning": "<trace source -> sink in 1-2 sentences>", "attacker_controlled": true|false, "safe_pattern": true|false,
 "vulnerable": true|false, "cwe": "CWE-<id>", "title": "<short name>", "severity": "critical|high|medium|low",
 "fix": "<concrete fix>"}"""

HUNT_SYS = """You are a senior application security auditor hunting zero-day vulnerabilities that static tools miss:
missing authorization / IDOR, authentication bypass (JWT algorithm or signature not enforced), business-logic flaws
(negative or zero amounts, quantities or prices accepted; check-then-act without a transaction), option/argument injection
(user value passed as a command-line argument that may start with "-"), prototype pollution, SSRF, race conditions,
integer underflow/overflow in length arithmetic, unchecked lengths. The lines in ALREADY_FOUND are known; do not repeat them.
Report only concrete bugs where you can name the line and the attacker input. Use the reference patterns.
Answer ONLY with JSON: {"findings": [{"line": <int>, "cwe": "CWE-<id>", "title": "<short>",
 "severity": "critical|high|medium|low", "evidence": "<source -> sink>", "fix": "<fix>"}]}
If nothing new, answer {"findings": []}."""

VERIFY_SYS = """You are a skeptical reviewer double-checking a finding from a junior auditor who often reports false positives.
First argue the SAFE side, then the VULNERABLE side, then decide.
Facts: Java DocumentBuilderFactory / SAXParserFactory resolve external entities BY DEFAULT (vulnerable unless
disallow-doctype-decl is set). Python pickle/yaml.load(Loader=yaml.Loader)/torch.load execute code. jwt.decode in Node
does not verify signatures. PHP include with a user variable is file inclusion.
Typical false positives to reject: bounded copies (snprintf with the buffer size, strncpy/memcpy limited by sizeof or a
checked length), parameterized SQL (? or %s placeholders passed separately), constant strings or file paths, argument
lists without a shell whose values cannot start with "-", data that is never attacker controlled, a CWE that does not
match the code on that line.
Answer ONLY with JSON:
{"why_safe": "<best argument that it is safe>", "why_vulnerable": "<best argument that it is exploitable, naming the
attacker input>", "attacker_input": "<the concrete source, or none>", "verdict": "confirmed" | "rejected"}"""


def numbered(lines: list[str], start: int, end: int) -> str:
    return "\n".join(f"{i:>5} | {lines[i - 1]}" for i in range(start, end + 1))


def parse_json(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, re.S)
        try:
            return json.loads(m.group(0)) if m else {}
        except json.JSONDecodeError:
            return {}


def truthy(v) -> bool:
    return v is True or str(v).strip().lower() in {"true", "yes", "1"}


# ----------------------------------------------------------------- agent loop per file
CALLERS: dict[str, list[str]] = {}   # function name -> call sites in OTHER files (filled by main)
DEF_RE = re.compile(r"^\s*(?:async\s+)?def\s+(\w+)|^\s*(?:export\s+)?(?:async\s+)?function\s+(\w+)|^func\s+(?:\([^)]*\)\s*)?(\w+)|^\s*(?:public|private|protected|static|\s)*[\w<>\[\]]+\s+(\w+)\s*\([^;]*\)\s*\{")


def build_callers(files: list[Path]) -> None:
    """Project-wide pass: where is each function called from, and with what?
    Lets the per-line check see taint that enters in another file."""
    defs, texts = {}, {}
    for f in files:
        try:
            texts[f] = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for l in texts[f]:
            m = DEF_RE.match(l)
            name = m and next((g for g in m.groups() if g), None)
            if name and len(name) > 3 and name not in ("main", "init", "__init__"):
                defs.setdefault(name, set()).add(f)
    for name, owners in defs.items():
        rx = re.compile(rf"\b{re.escape(name)}\s*\(")
        for f, ls in texts.items():
            if f in owners:
                continue
            for i, l in enumerate(ls, 1):
                if rx.search(l) and not DEF_RE.match(l) and not IMPORT_RE.match(l):
                    CALLERS.setdefault(name, []).append(f"{f.name}:{i}: {l.strip()[:120]}")


def enclosing_function(lines: list[str], n: int) -> str | None:
    for l in reversed(lines[:n]):
        m = DEF_RE.match(l)
        if m:
            return next((g for g in m.groups() if g), None)
    return None


def scan_file(path: Path, chunks, vectors, args) -> list[dict]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if not lines:
        return []
    lang = LANG.get(path.suffix.lower(), "unknown")
    hits = recon(lines)
    if lang not in ("C", "C++", "Rust", "Objective-C", "unknown"):
        # strcpy/sprintf/memcpy rules describe C memory; in PHP/Python/JS the same names mean something else
        hits = [h for h in hits if h["cwe"] not in ("CWE-787", "CWE-134", "CWE-416", "CWE-415", "CWE-190")
                or (h["cwe"] == "CWE-190" and not re.search(r"\b(int|long|unsigned)\s+\w+\s*=", lines[h["line"] - 1]))]
    if lang not in ("JavaScript", "TypeScript"):
        # prototype pollution only exists in JavaScript object models
        hits = [h for h in hits if h["cwe"] != "CWE-1321"]
    sources = taint_sources(lines)
    src_txt = "\n".join(sources) or "(none found by the tool; reason from the code)"
    print(f"\n[RECON]   {path}  ({lang}, {len(lines)} satir, {len(hits)} riskli nokta, {len(sources)} girdi kaynagi)")
    findings: list[dict] = []

    # --- step 2+3: targeted check of every recon hit (RAG + LLM)
    for h in hits:
        a, b = max(1, h["line"] - 15), min(len(lines), h["line"] + 6)
        refs = kb_for(h["cwe"], f"{h['hint']} {lang}\n{lines[h['line'] - 1].strip()}", chunks, vectors, k=2)
        ref_txt = "\n\n".join(r["text"][:1500] for r in refs)
        fn = enclosing_function(lines, h["line"])
        calls = CALLERS.get(fn or "", [])[:4]
        call_txt = (f"\n\nFUNCTION {fn}() IS CALLED FROM OTHER FILES (its parameters may carry attacker input):\n" + "\n".join(calls)) if calls else ""
        sus = lines[h["line"] - 1]
        if lang in ("Kotlin", "PHP", "Groovy", "Scala", "Dart", "Perl", "Ruby", "JavaScript", "TypeScript", "Shell") and \
                re.search(r"[\"`][^\"`]*(\$\{?[A-Za-z_]|#\{)", sus):
            call_txt += (f"\n\nLANGUAGE NOTE: in {lang}, $name / ${{expr}} / #{{expr}} inside a double-quoted or backtick string "
                         "is STRING INTERPOLATION (the value is pasted into the text), NOT a bind parameter.")
        user = (f"REFERENCE PATTERNS:\n{ref_txt}\n\nATTACKER INPUT SOURCES IN FILE:\n{src_txt}{call_txt}\n\n"
                f"CODE ({lang}, {path.name}):\n{numbered(lines, a, b)}\n\n"
                f"SUSPECT LINE {h['line']}: `{lines[h['line'] - 1].strip()}`  (static tool says: {h['hint']}, {h['cwe']})")
        t = time.time()
        raw = chat(CHECK_SYS, user)
        r = parse_json(raw)
        unchecked = not raw.strip()   # model never answered: keep the candidate, do not call it safe
        if h["cwe"] in NO_INPUT_CWES | {"CWE-329", "CWE-321", "CWE-347", "CWE-840"}:
            # no attacker input is needed for these: only an explicit safe pattern clears the recon hit
            vuln = unchecked or not truthy(r.get("safe_pattern"))
        else:
            vuln = unchecked or (truthy(r.get("vulnerable")) and not truthy(r.get("safe_pattern")))
        if not vuln and h["cwe"] == "CWE-89":
            # deterministic override: a non-constant variable pasted into SQL text is injectable
            # whatever the small model thinks (constants are ALL_CAPS and are left alone)
            m = re.search(r"(SELECT|INSERT|UPDATE|DELETE|WHERE|ORDER\s+BY|GROUP\s+BY|LIMIT|OFFSET)\b[^\n]*?(\$\{?|#\{|\{)([a-z_]\w*)", sus, re.I)
            if m and not m.group(3).isupper() and not re.search(r"\?\s*$|%s|:\w+\b", sus.split(m.group(3))[0][-3:]):
                vuln = True
                r.setdefault("title", "SQL built by string interpolation")
            sp = re.search(r"(?i)Sprintf\s*\(\s*\"[^\"]*\b(select|insert|update|delete|where|order\s+by|group\s+by|limit)\b[^\"]*%[sv][^\"]*\"\s*,\s*([^)]*)\)", sus)
            if sp and any(not a.strip().split(".")[-1].isupper() for a in sp.group(2).split(",") if a.strip()):
                vuln = True
                r.setdefault("title", "SQL built with Sprintf")
        print(f"[CHECK]   satir {h['line']:>4} {h['cwe']:<9} RAG={refs[0]['heading'].split(':')[0]:<9} -> "
              f"{'DOGRULANAMADI' if unchecked else 'ZAFIYET' if vuln else 'guvenli'} ({time.time() - t:.0f} sn)")
        if vuln:
            cwe = str(r.get("cwe") or h["cwe"])
            if (cwe == "CWE-1321" and lang not in ("JavaScript", "TypeScript")) or \
               (cwe in ("CWE-787", "CWE-134", "CWE-416", "CWE-415") and lang not in ("C", "C++", "Rust", "Objective-C", "unknown")):
                cwe = h["cwe"]   # the model picked a class that cannot exist in this language
            f = {"file": str(path), "line": h["line"], "cwe": cwe,
                 "title": (r.get("title") or h["hint"]) + (" (LLM dogrulayamadi - elle kontrol edin)" if unchecked else ""),
                 "severity": "medium" if unchecked else r.get("severity", "high"),
                 "evidence": r.get("reasoning", ""), "fix": r.get("fix", ""), "stage": "check"}
            findings.append(f)   # recon sink + focused CHECK: precise enough, see benchmark/README

    # --- step 4: open-ended hunt for what regex cannot see (logic / authz / zero-day)
    if not args.fast:
        known = ", ".join(str(f["line"]) for f in findings) or "none"
        win = args.window
        for s in range(1, len(lines) + 1, win - 10):
            e = min(len(lines), s + win - 1)
            code = numbered(lines, s, e)
            refs = retrieve(f"{lang} authorization logic flaw IDOR prototype pollution SSRF\n{code[:1200]}", chunks, vectors, k=args.k)
            user = (f"REFERENCE PATTERNS:\n" + "\n\n".join(r["text"][:1200] for r in refs) +
                    f"\n\nATTACKER INPUT SOURCES:\n{src_txt}\n\nALREADY_FOUND lines: {known}\n\n"
                    f"CODE ({lang}, {path.name}, lines {s}-{e}):\n{code}")
            t = time.time()
            got = [f for f in parse_json(chat(HUNT_SYS, user)).get("findings", []) if isinstance(f, dict)]
            print(f"[HUNT]    satir {s}-{e}: {len(got)} yeni aday ({time.time() - t:.0f} sn)")
            for f in got:
                try:
                    ln = int(f.get("line", 0))
                except (TypeError, ValueError):
                    continue
                if not (s <= ln <= e) or any(abs(ln - x["line"]) <= 1 for x in findings):
                    continue
                f.update(file=str(path), line=ln, stage="hunt")
                if args.no_verify or verify(f, lines, lang, chunks, vectors):
                    findings.append(f)
            if e == len(lines):
                break
    return sorted(findings, key=lambda f: f["line"])


# weaknesses that are bugs without a specific attacker input on that line
NO_INPUT_CWES = {"CWE-327", "CWE-328", "CWE-916", "CWE-338", "CWE-330", "CWE-798", "CWE-259", "CWE-295", "CWE-489",
                 "CWE-209", "CWE-532", "CWE-377", "CWE-379", "CWE-208"}


def verify(f: dict, lines: list[str], lang: str, chunks, vectors) -> bool:
    a, b = max(1, f["line"] - 12), min(len(lines), f["line"] + 8)
    refs = kb_for(str(f.get("cwe", "")).upper(), f"{f.get('title', '')} {f.get('evidence', '')}", chunks, vectors, k=1)
    user = (f"REFERENCE:\n{refs[0]['text'][:1200]}\n\nFINDING: {f.get('cwe')} {f.get('title')} at line {f['line']}\n"
            f"CLAIM: {f.get('evidence')}\n\nCODE ({lang}):\n{numbered(lines, a, b)}")
    v = parse_json(chat(VERIFY_SYS, user))
    src = str(v.get("attacker_input", "")).strip().lower()
    needs_input = str(f.get("cwe", "")).upper() not in NO_INPUT_CWES
    ok = str(v.get("verdict", "")).lower().startswith("confirm") and (not needs_input or src not in ("", "none", "n/a", "null"))
    reason = v.get("why_vulnerable" if ok else "why_safe", "")
    print(f"[VERIFY]  satir {f['line']:>4} {f.get('cwe')}: {'ONAYLANDI' if ok else 'reddedildi'} - {str(reason)[:90]}")
    return ok


def collect(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    return sorted(p for p in target.rglob("*")
                  if p.is_file() and p.suffix.lower() in LANG and not (set(p.parts) & SKIP_DIRS))


SEV_ORDER = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def to_markdown(findings: list[dict], files: list[Path], secs: float) -> str:
    out = [f"# SecScan RAG Raporu\n",
           f"- Model: `{LLM_MODEL}`  \n- Taranan dosya: {len(files)}  \n- Bulgu: **{len(findings)}**  \n- Sure: {secs:.0f} sn\n"]
    if not findings:
        out.append("Zafiyet bulunamadi.")
    for i, f in enumerate(sorted(findings, key=lambda f: (SEV_ORDER.get(str(f.get('severity')).lower(), 9), f["file"], f["line"])), 1):
        out.append(f"## {i}. [{str(f.get('severity', '?')).upper()}] {f.get('cwe', '?')} - {f.get('title', '')}\n"
                   f"- Konum: `{f['file']}:{f['line']}`\n- Kanit: {f.get('evidence', '')}\n- Duzeltme: {f.get('fix', '')}\n")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description="Offline RAG + LLM zero-day scanner (Ollama)")
    ap.add_argument("target", help="kaynak dosya veya klasor")
    ap.add_argument("--out", help="Markdown rapor dosyasi (JSON da yaninda yazilir)")
    ap.add_argument("--fast", action="store_true", help="sadece recon'un isaretledigi pencereleri analiz et")
    ap.add_argument("--no-verify", action="store_true", help="dogrulama adimini atla")
    ap.add_argument("--window", type=int, default=80, help="pencere boyu (satir)")
    ap.add_argument("-k", type=int, default=4, help="RAG'dan alinacak parca sayisi")
    args = ap.parse_args()

    target = Path(args.target)
    if not target.exists():
        sys.exit(f"[!] Bulunamadi: {target}")
    chunks, vectors = load_index()
    files = collect(target)
    print(f"[*] Model: {LLM_MODEL} | {len(files)} dosya | RAG: {len(chunks)} parca")
    t = time.time()
    findings = []
    build_callers(files)
    for p in files:
        try:
            findings += scan_file(p, chunks, vectors, args)
        except Exception as e:  # one bad file or a dead Ollama call must not stop the whole scan
            print(f"[!] {p} taranamadi: {type(e).__name__}: {e}")
    report = to_markdown(findings, files, time.time() - t)
    print("\n" + report)
    if args.out:
        Path(args.out).write_text(report, encoding="utf-8")
        Path(args.out).with_suffix(".json").write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[+] Rapor: {args.out}")


if __name__ == "__main__":
    main()
