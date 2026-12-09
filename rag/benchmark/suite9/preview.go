package preview

import (
	"errors"
	"html/template"
	"io"
	"net"
	"net/http"
	"net/url"
	"strings"
	"syscall"
	"time"
)
func publicOnly(network, address string, _ syscall.RawConn) error {
	host, _, err := net.SplitHostPort(address)
	ip := net.ParseIP(host)
	if err != nil || ip == nil || ip.IsLoopback() || ip.IsPrivate() || ip.IsLinkLocalUnicast() || ip.IsUnspecified() || ip.IsMulticast() {
		return errors.New("destination not allowed")
	}
	return nil
}
var client = &http.Client{Timeout: 5 * time.Second, Transport: &http.Transport{
	Proxy: nil, DialContext: (&net.Dialer{Timeout: 3 * time.Second, Control: publicOnly}).DialContext}}
var card = template.Must(template.New("card").Parse(`<div class="preview"><a href="{{.URL}}">{{.Title}}</a></div>`))

func Handler(w http.ResponseWriter, r *http.Request) {
	u, err := url.Parse(r.URL.Query().Get("url"))
	if err != nil || (u.Scheme != "http" && u.Scheme != "https") || u.Host == "" {
		http.Error(w, "invalid url", http.StatusBadRequest)
		return
	}
	resp, err := client.Get(u.String())
	if err != nil {
		http.Error(w, "fetch failed", http.StatusBadGateway)
		return
	}
	defer resp.Body.Close()
	body, _ := io.ReadAll(io.LimitReader(resp.Body, 64<<10))
	title, page := u.Host, string(body)
	if i, j := strings.Index(page, "<title>"), strings.Index(page, "</title>"); i >= 0 && j > i+7 {
		title = page[i+7 : j]
	}
	w.Header().Set("Content-Type", "text/html; charset=utf-8")
	card.Execute(w, struct{ URL, Title string }{u.String(), title})
}
