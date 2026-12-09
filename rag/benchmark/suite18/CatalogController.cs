using System;
using System.Collections.Generic;
using System.IO;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Data.SqlClient;
using Microsoft.Extensions.Configuration;

[ApiController]
[Route("catalog")]
public class CatalogController : ControllerBase
{
    private static readonly string AssetRoot = Path.GetFullPath("/srv/catalog/assets") + Path.DirectorySeparatorChar;
    private static readonly string[] SortColumns = { "name", "price", "updated_at" };
    private readonly string _conn;

    public CatalogController(IConfiguration cfg) => _conn = cfg.GetConnectionString("Catalog");

    [HttpGet("search")]
    public IActionResult Search(string term, string sort = "name")
    {
        var column = Array.IndexOf(SortColumns, sort) >= 0 ? sort : "name";
        using var db = new SqlConnection(_conn);
        db.Open();
        using var cmd = new SqlCommand($"SELECT TOP 50 id, name, price FROM products WHERE name LIKE @term ORDER BY {column}", db);
        cmd.Parameters.AddWithValue("@term", "%" + (term ?? "") + "%");
        using var rd = cmd.ExecuteReader();
        var list = new List<object>();
        while (rd.Read()) list.Add(new { id = rd.GetInt32(0), name = rd.GetString(1), price = rd.GetDecimal(2) });
        return Ok(list);
    }

    [HttpGet("asset")]
    public IActionResult Asset(string file)
    {
        var full = Path.GetFullPath(Path.Combine(AssetRoot, file ?? ""));
        if (!full.StartsWith(AssetRoot, StringComparison.Ordinal) || !System.IO.File.Exists(full))
            return NotFound();
        return PhysicalFile(full, "application/octet-stream");
    }
}
