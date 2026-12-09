using System;
using System.Collections.Generic;
using System.IO;
using System.Security.Cryptography;
using System.Xml;
using Microsoft.Data.SqlClient;

namespace Acme.Catalog
{
    public class FeedImporter
    {
        public IReadOnlyList<string> Import(Stream feed, SqlConnection conn, int tenantId)
        {
            var settings = new XmlReaderSettings { DtdProcessing = DtdProcessing.Prohibit, XmlResolver = null };
            var imported = new List<string>();
            using var reader = XmlReader.Create(feed, settings);
            while (!reader.EOF)
            {
                if (reader.NodeType == XmlNodeType.Element && reader.Name == "sku")
                {
                    var sku = reader.ReadElementContentAsString().Trim();
                    using var cmd = new SqlCommand("INSERT INTO products (tenant_id, sku) VALUES (@tenant, @sku)", conn);
                    cmd.Parameters.AddWithValue("@tenant", tenantId);
                    cmd.Parameters.AddWithValue("@sku", sku);
                    cmd.ExecuteNonQuery();
                    imported.Add(sku);
                }
                else
                {
                    reader.Read();
                }
            }
            return imported;
        }

        public static string NewApiKey()
        {
            return Convert.ToBase64String(RandomNumberGenerator.GetBytes(32));
        }
    }
}
