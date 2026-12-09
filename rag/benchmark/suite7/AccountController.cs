using System.Threading.Tasks;
using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.Configuration;

namespace Shop.Controllers
{
    public class User
    {
        public int Id { get; set; }
        public string DisplayName { get; set; }
        public string Email { get; set; }
        public bool IsAdmin { get; set; }
        public decimal CreditLimit { get; set; }
    }

    [Route("api/account")]
    public class AccountController : Controller
    {
        private readonly ShopContext _db;
        private readonly string _serviceKey;

        public AccountController(ShopContext db, IConfiguration cfg)
        {
            _db = db;
            _serviceKey = cfg["ServiceKey"];
        }

        [Authorize]
        [HttpPost("me/profile")]
        public async Task<IActionResult> UpdateProfile()
        {
            var id = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier));
            var user = await _db.Users.FirstOrDefaultAsync(u => u.Id == id);
            if (user == null) return NotFound();
            await TryUpdateModelAsync(user);
            await _db.SaveChangesAsync();
            return Ok(user);
        }

        [HttpPost("sync")]
        public IActionResult Sync([FromHeader(Name = "X-Service-Key")] string key)
        {
            if (key == null || !key.Equals(_serviceKey)) return Unauthorized();
            return Ok(new { synced = true });
        }
    }
}
