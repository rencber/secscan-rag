using System.Security.Cryptography;
using System.Text;
using Microsoft.Data.SqlClient;

public record ResetRequest(string Email);
public interface IMailer { Task SendResetAsync(string email, string token); }

public static class AccountEndpoints
{
    public static void Map(WebApplication app, string connString)
    {
        app.MapPost("/accounts/reset", async (ResetRequest req, IMailer mailer) =>
        {
            var token = Convert.ToHexString(RandomNumberGenerator.GetBytes(32));
            var digest = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes(token)));
            await using var conn = new SqlConnection(connString);
            await conn.OpenAsync();
            await using var cmd = new SqlCommand("UPDATE users SET reset_digest = @d, reset_expires = @e WHERE email = @m", conn);
            cmd.Parameters.AddWithValue("@d", digest);
            cmd.Parameters.AddWithValue("@e", DateTime.UtcNow.AddMinutes(30));
            cmd.Parameters.AddWithValue("@m", req.Email);
            if (await cmd.ExecuteNonQueryAsync() == 1)
                await mailer.SendResetAsync(req.Email, token);
            return Results.Accepted();
        });
    }

    public static string HashPassword(string password)
    {
        var salt = RandomNumberGenerator.GetBytes(16);
        var key = Rfc2898DeriveBytes.Pbkdf2(password, salt, 600_000, HashAlgorithmName.SHA256, 32);
        return $"{Convert.ToBase64String(salt)}.{Convert.ToBase64String(key)}";
    }

    public static bool VerifyPassword(string password, string stored)
    {
        var parts = stored.Split('.');
        if (parts.Length != 2) return false;
        var salt = Convert.FromBase64String(parts[0]);
        var expected = Convert.FromBase64String(parts[1]);
        var actual = Rfc2898DeriveBytes.Pbkdf2(password, salt, 600_000, HashAlgorithmName.SHA256, 32);
        return CryptographicOperations.FixedTimeEquals(actual, expected);
    }
}
