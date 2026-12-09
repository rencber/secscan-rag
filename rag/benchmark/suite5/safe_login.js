// Reviewed: no known vulnerabilities (false-positive control).
const SLUG = /^[a-z0-9-]{1,40}$/;

function validSlug(s) {
  return typeof s === 'string' && SLUG.test(s);
}

function afterLogin(req, res) {
  const target = String(req.query.redirect || '/');
  if (!target.startsWith('/') || target.startsWith('//') || target.includes('\\')) return res.redirect('/');
  res.redirect(target);
}

module.exports = { validSlug, afterLogin };
