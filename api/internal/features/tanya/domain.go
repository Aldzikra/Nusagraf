package tanya

import (
	"context"
	"errors"
)

var (
	ErrInvalidQuestion = errors.New("question cannot be empty")
	ErrNoContext       = errors.New("no relevant papers found")
)

type Source struct {
	ID       string
	Title    string
	Year     int
	Abstract string
	DOI      string
}

type Answer struct {
	Text    string
	Sources []Source
}

type Repository interface {
	FindRelevant(ctx context.Context, query string, limit int) ([]Source, error)
}

type LLMClient interface {
	Ask(ctx context.Context, systemPrompt, userPrompt string) (string, error)
}
