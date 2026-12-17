package search

import (
	"context"
	"errors"
)

var ErrEmptyQuery = errors.New("query field are empty")

type Paper struct {
	ID           string
	Title        string
	Abstract     string
	Year         int
	DOI          string
	CitedByCount int
	Language     string
}


type Repository interface {
	FindPapersByQuery(ctx context.Context, query string, qty int) ([]Paper, error)
}
