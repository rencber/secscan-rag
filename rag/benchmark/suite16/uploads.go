package main

import (
	"log"
	"os"
	"path/filepath"

	"github.com/gofiber/fiber/v2"
)

const avatarRoot = "/srv/app/avatars"

type avatarReq struct {
	Owner string
	Name  string
}

func avatarPath(r avatarReq) string {
	return filepath.Join(avatarRoot, filepath.Base(r.Owner), r.Name)
}

func main() {
	app := fiber.New()

	app.Get("/avatars/:owner", func(c *fiber.Ctx) error {
		req := avatarReq{Owner: c.Params("owner"), Name: c.Query("file", "default.png")}
		data, err := os.ReadFile(avatarPath(req))
		if err != nil {
			return c.SendStatus(fiber.StatusNotFound)
		}
		c.Set(fiber.HeaderContentType, "image/png")
		return c.Send(data)
	})

	log.Fatal(app.Listen(":8080"))
}
