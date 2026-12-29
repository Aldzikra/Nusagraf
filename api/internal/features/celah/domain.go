package celah

import (
	"context"
	"errors"
)

var (
	ErrInvalidTopic   = errors.New("invalid topic")
	ErrTopicNotFound  = errors.New("topic not found")
	ErrReportNotReady = errors.New("gap report not ready")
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

type RankedGap struct {
	Name        string
	Alone       int
	Both        int
	BothAllTime int
	Score       int
}

type GapInsight struct {
	Title     string
	Topics    []string
	Reason    string
	Direction string
}

type GapReport struct {
	Gaps     []RankedGap
	Insights []GapInsight
}

type GapFinder interface {
	FindGap(ctx context.Context, topic string) (GapResult, error)
	GapReport(ctx context.Context, workspace_id string) (GapReport, error)
}
