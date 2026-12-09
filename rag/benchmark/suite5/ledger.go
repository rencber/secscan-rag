package ledger

import (
	"archive/zip"
	"errors"
	"io"
	"os"
	"path/filepath"
)

type Account struct {
	ID      string
	Balance int64
}

var accounts = map[string]*Account{}

// Withdraw is called concurrently from many HTTP handler goroutines.
func Withdraw(id string, amount int64) error {
	acc := accounts[id]
	if acc.Balance < amount {
		return errors.New("insufficient funds")
	}
	acc.Balance -= amount
	return nil
}

// ImportStatements unpacks an uploaded zip of bank statements.
func ImportStatements(zipPath, dest string) error {
	r, err := zip.OpenReader(zipPath)
	if err != nil {
		return err
	}
	defer r.Close()
	for _, f := range r.File {
		target := filepath.Join(dest, f.Name)
		rc, _ := f.Open()
		out, _ := os.Create(target)
		io.Copy(out, rc)
		out.Close()
		rc.Close()
	}
	return nil
}
