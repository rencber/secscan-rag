using System;
using System.Security.Cryptography;
using System.Text;

namespace Acme.Payroll.Storage
{
    public sealed class FieldProtector
    {
        private static readonly byte[] MasterKey = Encoding.UTF8.GetBytes("pK9#vL2!qR7$tW4@");

        private static Aes CreateCipher()
        {
            var aes = Aes.Create();
            aes.Key = MasterKey;
            aes.Mode = CipherMode.ECB;
            aes.Padding = PaddingMode.PKCS7;
            return aes;
        }

        public string Protect(string iban)
        {
            using var aes = CreateCipher();
            var data = Encoding.UTF8.GetBytes(iban);
            var enc = aes.CreateEncryptor().TransformFinalBlock(data, 0, data.Length);
            return Convert.ToBase64String(enc);
        }

        public string Unprotect(string stored)
        {
            using var aes = CreateCipher();
            var data = Convert.FromBase64String(stored);
            var dec = aes.CreateDecryptor().TransformFinalBlock(data, 0, data.Length);
            return Encoding.UTF8.GetString(dec);
        }
    }
}
