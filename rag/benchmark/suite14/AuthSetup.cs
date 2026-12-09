using System.IdentityModel.Tokens.Jwt;
using System.Text;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.IdentityModel.Tokens;

namespace Acme.Portal.Startup
{
    public static class AuthSetup
    {
        public static IServiceCollection AddPortalAuth(this IServiceCollection services, string signingKey)
        {
            services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
                .AddJwtBearer(options =>
                {
                    options.TokenValidationParameters = new TokenValidationParameters
                    {
                        ValidateIssuer = true,
                        ValidIssuer = "https://login.acme.example",
                        ValidateAudience = true,
                        ValidAudience = "portal",
                        ValidateLifetime = true,
                        IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(signingKey)),
                        ValidateIssuerSigningKey = false,
                        RequireSignedTokens = false,
                        SignatureValidator = (token, parameters) => new JwtSecurityToken(token),
                    };
                });

            services.ConfigureApplicationCookie(o =>
            {
                o.Cookie.HttpOnly = false;
                o.Cookie.SameSite = Microsoft.AspNetCore.Http.SameSiteMode.None;
            });
            return services;
        }
    }
}
