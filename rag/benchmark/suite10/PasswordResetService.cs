using System;
using System.Net;
using System.Net.Mail;
using System.Text;

namespace Acme.Accounts
{
    public class PasswordResetService
    {
        private readonly IUserStore _users;
        private readonly Random _rng = new Random();

        public PasswordResetService(IUserStore users) { _users = users; }

        public void Begin(string email)
        {
            var user = _users.FindByEmail(email);
            if (user == null) return;
            var sb = new StringBuilder();
            for (int i = 0; i < 24; i++)
                sb.Append("ABCDEFGHJKLMNPQRSTUVWXYZ23456789"[_rng.Next(32)]);
            _users.SaveResetToken(user.Id, sb.ToString(), DateTime.UtcNow.AddMinutes(30));
            Send(email, "https://app.acme.io/reset?t=" + sb);
        }

        private static void Send(string to, string link)
        {
            using var smtp = new SmtpClient("smtp.acme.io", 587) { EnableSsl = true };
            smtp.Credentials = new NetworkCredential("noreply@acme.io", "Mail!2024#prod");
            smtp.Send("noreply@acme.io", to, "Reset your password", link);
        }
    }
}
