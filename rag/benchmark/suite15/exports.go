package main

import (
	"net/http"
	"os/exec"
	"path/filepath"

	"github.com/labstack/echo/v4"
)

type ExportRequest struct {
	Dataset string `json:"dataset"`
	Format  string `json:"format"`
}

const exportRoot = "/srv/exports"

func archivePath(req ExportRequest) string {
	return filepath.Join(exportRoot, req.Dataset+".tar.gz")
}

func download(c echo.Context) error {
	name := c.QueryParam("file")
	return c.File(filepath.Join(exportRoot, name))
}

func createExport(c echo.Context) error {
	var req ExportRequest
	if err := c.Bind(&req); err != nil {
		return c.NoContent(http.StatusBadRequest)
	}
	script := "dump-dataset --format " + req.Format + " > " + archivePath(req)
	out, err := exec.Command("/bin/sh", "-c", script).CombinedOutput()
	if err != nil {
		return c.String(http.StatusInternalServerError, string(out))
	}
	return c.JSON(http.StatusAccepted, map[string]string{"status": "queued"})
}

func main() {
	e := echo.New()
	e.GET("/exports/download", download)
	e.POST("/exports", createExport)
	e.Logger.Fatal(e.Start(":8080"))
}
