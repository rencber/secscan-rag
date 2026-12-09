// Reviewed: no known vulnerabilities (false-positive control).
using System.IO;
using Microsoft.AspNetCore.Mvc;

public class SafeReportsController : Controller
{
    private static readonly string Root = Path.GetFullPath("/srv/reports") + Path.DirectorySeparatorChar;

    [HttpGet("/safe/reports/file")]
    public IActionResult Download(string name)
    {
        var full = Path.GetFullPath(Path.Combine(Root, name));
        if (!full.StartsWith(Root))
            return BadRequest();
        return PhysicalFile(full, "application/pdf");
    }
}
