using System;
using System.Collections.Generic;
using System.DirectoryServices;
using System.Security.Cryptography;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Authorize]
public class DirectoryController : ControllerBase
{
    private readonly string _ldapPath = Environment.GetEnvironmentVariable("LDAP_PATH");

    [HttpGet("directory/search")]
    public IActionResult Search([FromQuery] string dept, [FromQuery] string q)
    {
        using var entry = new DirectoryEntry(_ldapPath);
        using var searcher = new DirectorySearcher(entry);
        searcher.Filter = $"(&(objectClass=person)(department={dept})(cn=*{q}*))";
        searcher.PropertiesToLoad.Add("cn");
        searcher.PropertiesToLoad.Add("mail");
        var results = new List<object>();
        foreach (SearchResult r in searcher.FindAll())
            results.Add(new { name = r.Properties["cn"][0], mail = r.Properties["mail"][0] });
        return Ok(results);
    }

    [HttpPost("directory/session")]
    public IActionResult StartSession()
    {
        var token = Convert.ToBase64String(RandomNumberGenerator.GetBytes(32));
        SessionStore.Bind(token, User.Identity.Name);
        Response.Cookies.Append("dir_session", token, new CookieOptions { HttpOnly = false, Secure = false, SameSite = SameSiteMode.Lax });
        return NoContent();
    }
}
