using System;
using System.Linq;
using System.Security.Cryptography;
using System.Text;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

public class PasswordResetController : Controller
{
    private readonly AppDbContext _db;
    private readonly IEmailSender _mail;

    public PasswordResetController(AppDbContext db, IEmailSender mail) { _db = db; _mail = mail; }

    [HttpPost("/account/forgot")]
    public async Task<IActionResult> Forgot([FromForm] string email)
    {
        var user = await _db.Users.SingleOrDefaultAsync(u => u.Email == email);
        if (user != null)
        {
            var rng = new Random((int)DateTime.UtcNow.Ticks);
            var token = rng.Next(100000, 999999).ToString();
            user.ResetToken = token;
            user.ResetExpires = DateTime.UtcNow.AddHours(1);
            await _db.SaveChangesAsync();
            await _mail.SendAsync(email, "Password reset", $"Your reset code: {token}");
        }
        return Ok();
    }

    [HttpPost("/account/reset")]
    public async Task<IActionResult> Reset([FromForm] string email, [FromForm] string code, [FromForm] string newPassword)
    {
        var user = await _db.Users.SingleOrDefaultAsync(u => u.Email == email);
        if (user == null || user.ResetToken == null || user.ResetToken != code || user.ResetExpires < DateTime.UtcNow)
            return BadRequest();
        user.PasswordHash = HashPassword(newPassword);
        user.ResetToken = null;
        await _db.SaveChangesAsync();
        return Ok();
    }

    private static string HashPassword(string pw)
    {
        using var md5 = MD5.Create();
        var bytes = md5.ComputeHash(Encoding.UTF8.GetBytes(pw));
        return Convert.ToHexString(bytes);
    }
}
