package celah

import (
	"context"
	"errors"
)

var (
	ErrInvalidTopic  = errors.New("invalid topic")
	ErrTopicNotFound = errors.New("topic not found")
)

type PaperSummary struct {
	ID       string
	Title    string
	Year     int
	Abstract string
	DOI      string
	Language string
}

type GapResult struct {
	Topic      string
	PaperCount int
	Papers     []PaperSummary
	Analysis   string
}

type Repository interface {
	FindPaperByTopic(ctx context.Context, topic string) ([]PaperSummary, error)
}

type LLMClient interface {
	Ask(ctx context.Context, systemPrompt, userPrompt string) (string, error)
}
