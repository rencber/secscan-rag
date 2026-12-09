package reports

import (
	"archive/zip"
	"io"
	"net/http"
	"os"
	"path/filepath"
	"strings"
)

type exportReq struct {
	Tenant string
	Report string
}

const reportRoot = "/srv/reports"

func parseExport(r *http.Request) exportReq {
	return exportReq{
		Tenant: r.Header.Get("X-Tenant"),
		Report: strings.TrimSuffix(r.URL.Query().Get("name"), ".csv"),
	}
}

func ExportHandler(w http.ResponseWriter, r *http.Request) {
	req := parseExport(r)
	if req.Tenant == "" || req.Report == "" {
		http.Error(w, "missing", http.StatusBadRequest)
		return
	}
	src := filepath.Join(reportRoot, req.Tenant, req.Report+".csv")
	f, err := os.Open(src)
	if err != nil {
		http.NotFound(w, r)
		return
	}
	defer f.Close()
	w.Header().Set("Content-Type", "application/zip")
	zw := zip.NewWriter(w)
	entry, _ := zw.Create(filepath.Base(src))
	io.Copy(entry, f)
	zw.Close()
}
