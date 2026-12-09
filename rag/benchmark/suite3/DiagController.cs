using System.Diagnostics;
using System.IO;
using System.Runtime.Serialization.Formatters.Binary;
using Microsoft.AspNetCore.Mvc;

public class DiagController : Controller
{
    [HttpGet("/diag/ping")]
    public IActionResult Ping(string host)
    {
        var p = Process.Start("cmd.exe", "/c ping -n 1 " + host);
        p.WaitForExit();
        return Ok();
    }

    [HttpPost("/diag/state")]
    public IActionResult Restore()
    {
        var formatter = new BinaryFormatter();
        var state = formatter.Deserialize(Request.Body);
        return Ok(state.ToString());
    }
}
