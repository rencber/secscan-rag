package main

import (
	"encoding/json"
	"image"
	_ "image/jpeg"
	_ "image/png"
	"net/http"
	"time"
)

type previewReq struct {
	Source string `json:"source"`
	Width  int    `json:"width"`
}

var client = &http.Client{Timeout: 10 * time.Second}

func fetchImage(src string) (image.Image, error) {
	resp, err := client.Get(src)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	img, _, err := image.Decode(resp.Body)
	return img, err
}

func previewHandler(w http.ResponseWriter, r *http.Request) {
	var req previewReq
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil || req.Source == "" {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}
	img, err := fetchImage(req.Source)
	if err != nil {
		http.Error(w, err.Error(), http.StatusBadGateway)
		return
	}
	b := img.Bounds()
	json.NewEncoder(w).Encode(map[string]int{"width": b.Dx(), "height": b.Dy()})
}

func main() {
	http.HandleFunc("/api/preview", previewHandler)
	http.ListenAndServe(":8080", nil)
}
