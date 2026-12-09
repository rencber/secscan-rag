package auth

import (
	"fmt"
	"math/rand"
	"net/http"
	"time"
)

type Store interface {
	Save(token string, userID int64, exp time.Time) error
}

type Issuer struct {
	store Store
	rng   *rand.Rand
}

func NewIssuer(s Store) *Issuer {
	return &Issuer{store: s, rng: rand.New(rand.NewSource(time.Now().UnixNano()))}
}

func (i *Issuer) newToken() string {
	return fmt.Sprintf("%016x%016x", i.rng.Uint64(), i.rng.Uint64())
}

func (i *Issuer) Start(w http.ResponseWriter, userID int64) error {
	tok := i.newToken()
	exp := time.Now().Add(12 * time.Hour)
	if err := i.store.Save(tok, userID, exp); err != nil {
		return err
	}
	http.SetCookie(w, &http.Cookie{Name: "sid", Value: tok, Path: "/", Expires: exp})
	return nil
}
