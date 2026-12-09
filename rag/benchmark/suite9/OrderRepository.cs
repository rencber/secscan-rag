using System.Collections.Generic;
using System.IO;
using System.Xml;
using Microsoft.Data.SqlClient;
using Microsoft.Extensions.Configuration;
namespace Shop.Data
{
    public record OrderDto(int Id, decimal Total, string Status);
    public class OrderRepository
    {
        private readonly string _connStr;
        public OrderRepository(IConfiguration config) => _connStr = config.GetConnectionString("Orders");

        public List<OrderDto> Search(int customerId, string status)
        {
            var result = new List<OrderDto>();
            using var conn = new SqlConnection(_connStr);
            using var cmd = new SqlCommand(
                "SELECT Id, Total, Status FROM Orders WHERE CustomerId = @cid AND Status = @status ORDER BY CreatedAt DESC",
                conn);
            cmd.Parameters.AddWithValue("@cid", customerId);
            cmd.Parameters.AddWithValue("@status", status ?? "");
            conn.Open();
            using var reader = cmd.ExecuteReader();
            while (reader.Read())
                result.Add(new OrderDto(reader.GetInt32(0), reader.GetDecimal(1), reader.GetString(2)));
            return result;
        }
        public List<(string Sku, int Qty)> ParseManifest(Stream xml)
        {
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null, MaxCharactersInDocument = 1_000_000 };
            var items = new List<(string, int)>();
            using var reader = XmlReader.Create(xml, settings);
            while (reader.Read())
            {
                if (reader.NodeType != XmlNodeType.Element || reader.Name != "item") continue;
                var sku = reader.GetAttribute("sku");
                if (!string.IsNullOrEmpty(sku) && int.TryParse(reader.GetAttribute("qty"), out var qty) && qty > 0 && qty <= 1000)
                    items.Add((sku, qty));
            }
            return items;
        }
    }
}
