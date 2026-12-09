using System;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;

public class TokenService
{
    private readonly byte[] _hmacKey;
    private readonly byte[] _aesKey;
    public TokenService(byte[] hmacKey, byte[] aesKey) { _hmacKey = hmacKey; _aesKey = aesKey; }

    public JsonElement? Validate(string token)
    {
        var parts = token.Split('.');
        if (parts.Length != 3) return null;
        var header = JsonDocument.Parse(Decode(parts[0])).RootElement;
        var alg = header.GetProperty("alg").GetString();
        if (alg == "HS256")
        {
            using var h = new HMACSHA256(_hmacKey);
            var sig = h.ComputeHash(Encoding.ASCII.GetBytes(parts[0] + "." + parts[1]));
            if (!CryptographicOperations.FixedTimeEquals(sig, Decode(parts[2]))) return null;
        }
        else if (alg != "none") return null;
        return JsonDocument.Parse(Decode(parts[1])).RootElement;
    }

    public string SealCardRef(string cardRef)
    {
        using var aes = Aes.Create();
        aes.Key = _aesKey;
        aes.Mode = CipherMode.ECB;
        aes.Padding = PaddingMode.PKCS7;
        var plain = Encoding.UTF8.GetBytes(cardRef);
        var sealedBytes = aes.CreateEncryptor().TransformFinalBlock(plain, 0, plain.Length);
        return Convert.ToBase64String(sealedBytes);
    }

    private static byte[] Decode(string s)
    {
        s = s.Replace('-', '+').Replace('_', '/');
        return Convert.FromBase64String(s.PadRight(s.Length + (4 - s.Length % 4) % 4, '='));
    }
}
