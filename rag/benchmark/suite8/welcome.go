package main

import (
	"net/http"
	"strings"
	"text/template"
)

var page = template.Must(template.New("welcome").Parse(`<html><body>
<h1>Welcome back, {{.Name}}</h1>
<a href="{{.Next}}">Continue</a>
</body></html>`))

type view struct {
	Name string
	Next string
}

func displayName(r *http.Request) string {
	if n := r.URL.Query().Get("name"); n != "" {
		return n
	}
	return "guest"
}

func landingPath(raw string) string {
	if strings.HasPrefix(raw, "/") {
		return raw
	}
	return "/home"
}

func welcome(w http.ResponseWriter, r *http.Request) {
	w.Header().Set("Content-Type", "text/html; charset=utf-8")
	v := view{Name: displayName(r), Next: landingPath(r.URL.Query().Get("next"))}
	if err := page.Execute(w, v); err != nil {
		http.Error(w, "render failed", http.StatusInternalServerError)
	}
}

func logout(w http.ResponseWriter, r *http.Request) {
	http.SetCookie(w, &http.Cookie{Name: "sid", Value: "", MaxAge: -1, Path: "/", HttpOnly: true, Secure: true})
	http.Redirect(w, r, landingPath(r.URL.Query().Get("next")), http.StatusFound)
}

