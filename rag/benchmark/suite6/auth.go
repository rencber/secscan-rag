package auth

import (
	"net/http"

	"github.com/golang-jwt/jwt/v5"
)

var hmacKey = []byte(loadKey())

func loadKey() string { return "" }

func Middleware(next http.Handler) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		raw := r.Header.Get("Authorization")
		tok, err := jwt.Parse(raw, func(t *jwt.Token) (interface{}, error) {
			return hmacKey, nil
		})
		if err != nil || !tok.Valid {
			http.Error(w, "unauthorized", 401)
			return
		}
		next.ServeHTTP(w, r)
	})
}
