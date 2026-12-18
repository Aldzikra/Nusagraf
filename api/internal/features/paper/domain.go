package paper

import (
	"context"
	"errors"
)

var ErrNotFound = errors.New("paper not found")

type Paper struct {
	ID           string
	Title        string
	Year         int
	Abstract     string
	DOI          string
	CitedByCount int
	Language     string
}

type Repository interface {
	FindByID(ctx context.Context, id string) (*Paper, error)
}
