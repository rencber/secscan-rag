using System.Collections.Generic;
using System.IO;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Newtonsoft.Json;

namespace Acme.Portal.Controllers;

public class DashboardLayout
{
    public string Theme { get; set; } = "light";
    public List<object> Widgets { get; set; } = new();
}

public interface ILayoutStore
{
    Task SaveAsync(string owner, DashboardLayout layout);
}

[Authorize]
[ApiController]
[Route("api/layout")]
public class LayoutController : ControllerBase
{
    private static readonly JsonSerializerSettings Settings = new()
    {
        TypeNameHandling = TypeNameHandling.Auto,
        MaxDepth = 32
    };

    private readonly ILayoutStore _store;

    public LayoutController(ILayoutStore store) => _store = store;

    [HttpPost("import")]
    public async Task<IActionResult> Import()
    {
        using var reader = new StreamReader(Request.Body);
        var json = await reader.ReadToEndAsync();
        var layout = JsonConvert.DeserializeObject<DashboardLayout>(json, Settings);
        if (layout == null) return BadRequest();
        await _store.SaveAsync(User.Identity!.Name!, layout);
        return Ok(new { widgets = layout.Widgets.Count });
    }
}
