package avatars

import (
	"io"
	"net/http"
	"os"
	"path/filepath"
	"time"

	"github.com/gin-gonic/gin"
)

type importRequest struct {
	Source   string `json:"source"`
	Filename string `json:"filename"`
}

var client = &http.Client{Timeout: 10 * time.Second}

const storeRoot = "/var/lib/app/avatars"

func ImportAvatar(c *gin.Context) {
	var req importRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "bad request"})
		return
	}
	resp, err := client.Get(req.Source)
	if err != nil {
		c.JSON(http.StatusBadGateway, gin.H{"error": "fetch failed"})
		return
	}
	defer resp.Body.Close()

	dest := filepath.Join(storeRoot, c.GetString("userID"), req.Filename)
	f, err := os.Create(dest)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "store failed"})
		return
	}
	defer f.Close()
	io.Copy(f, io.LimitReader(resp.Body, 2<<20))
	c.JSON(http.StatusOK, gin.H{"stored": filepath.Base(dest)})
}
