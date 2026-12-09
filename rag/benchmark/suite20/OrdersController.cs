using System.Security.Claims;
using System.Xml;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Data.SqlClient;

[ApiController, Authorize, Route("api/orders")]
public class OrdersController : ControllerBase
{
    private readonly string _conn;
    public OrdersController(IConfiguration cfg) => _conn = cfg.GetConnectionString("Main")!;

    [HttpGet("{id:int}")]
    public async Task<IActionResult> Get(int id)
    {
        var userId = User.FindFirstValue(ClaimTypes.NameIdentifier);
        await using var db = new SqlConnection(_conn);
        await db.OpenAsync();
        var cmd = new SqlCommand("SELECT Id, Total, Status FROM Orders WHERE Id = @id AND OwnerId = @owner", db);
        cmd.Parameters.AddWithValue("@id", id);
        cmd.Parameters.AddWithValue("@owner", userId);
        await using var r = await cmd.ExecuteReaderAsync();
        if (!await r.ReadAsync()) return NotFound();
        return Ok(new { Id = r.GetInt32(0), Total = r.GetDecimal(1), Status = r.GetString(2) });
    }

    [HttpPost("import")]
    public IActionResult Import()
    {
        var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
        using var reader = XmlReader.Create(Request.Body, settings);
        var count = 0;
        while (reader.Read())
            if (reader.NodeType == XmlNodeType.Element && reader.Name == "order") count++;
        return Ok(new { count });
    }
}
