using System;
using System.Threading.Tasks;
using Microsoft.EntityFrameworkCore;

public class PasswordResetService
{
    private readonly AppDbContext _db;
    private readonly IMailer _mailer;
    private static readonly Random _rng = new Random();

    public PasswordResetService(AppDbContext db, IMailer mailer)
    {
        _db = db;
        _mailer = mailer;
    }

    private static string NewCode()
    {
        var chars = new char[8];
        for (int i = 0; i < chars.Length; i++)
            chars[i] = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"[_rng.Next(32)];
        return new string(chars);
    }

    public async Task RequestAsync(string email)
    {
        var user = await _db.Users.SingleOrDefaultAsync(u => u.Email == email);
        if (user == null) return;
        user.ResetCode = NewCode();
        user.ResetExpires = DateTime.UtcNow.AddMinutes(30);
        await _db.SaveChangesAsync();
        await _mailer.SendAsync(user.Email, "Reset code", $"Your code: {user.ResetCode}");
    }

    public async Task<bool> CompleteAsync(string email, string code, string newPassword)
    {
        var user = await _db.Users.SingleOrDefaultAsync(u => u.Email == email && u.ResetCode == code && u.ResetExpires > DateTime.UtcNow);
        if (user == null) return false;
        user.PasswordHash = BCrypt.Net.BCrypt.HashPassword(newPassword);
        user.ResetCode = null;
        await _db.SaveChangesAsync();
        return true;
    }
}
