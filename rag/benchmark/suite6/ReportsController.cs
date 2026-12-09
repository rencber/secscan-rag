using System.IO;
using System.Xml;
using Microsoft.AspNetCore.Mvc;

public class ReportsController : Controller
{
    private const string Root = "/srv/reports";

    [HttpGet("/reports/file")]
    public IActionResult Download(string name)
    {
        var full = Path.Combine(Root, name);
        return PhysicalFile(full, "application/pdf");
    }

    [HttpPost("/reports/import")]
    public IActionResult Import()
    {
        var doc = new XmlDocument();
        doc.XmlResolver = new XmlUrlResolver();
        doc.Load(Request.Body);
        return Ok(doc.DocumentElement?.Name);
    }
}
