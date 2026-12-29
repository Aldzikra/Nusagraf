package celah

import (
	"context"
	"errors"
	"fmt"
	"net/http"
	"net/url"
	"time"

	aiclient "github.com/aldzikra/nusagraf/pkg/ai-client"
)

type AIGapFinder struct {
	BaseUrl string
	Client  *http.Client
}

func NewAIGapFinder(baseUrl string) *AIGapFinder {
	return &AIGapFinder{
		BaseUrl: baseUrl,
		Client:  &http.Client{Timeout: 120 * time.Second},
	}
}

func (f *AIGapFinder) FindGap(ctx context.Context, topic string) (GapResult, error) {
	endpoint := f.BaseUrl + "/celah?topic=" + url.QueryEscape(topic)

	var res GapResultRes
	if err := aiclient.GetJSON(ctx, f.Client, endpoint, &res); err != nil {
		var statusErr *aiclient.StatusError
		if errors.As(err, &statusErr) && statusErr.Code == http.StatusNotFound {
			return GapResult{}, ErrTopicNotFound
		}

		return GapResult{}, fmt.Errorf("find gap from ai-service: %w", err)
	}

	papers := make([]PaperSummary, 0, len(res.Papers))
	for _, p := range res.Papers {
		papers = append(papers, PaperSummary(p))
	}

	return GapResult{
		Topic:      res.Topic,
		PaperCount: res.PaperCount,
		Papers:     papers,
		Analysis:   res.Analysis,
	}, nil
}

func (f *AIGapFinder) GapReport(ctx context.Context, workspace_id string) (GapReport, error) {
	endpoint := f.BaseUrl + "/celah/workspaces/" + url.PathEscape(workspace_id)

	var res GapReportRes
	if err := aiclient.GetJSON(ctx, f.Client, endpoint, &res); err != nil {
		var statusErr *aiclient.StatusError
		if errors.As(err, &statusErr) && statusErr.Code == http.StatusNotFound {
			return GapReport{}, ErrReportNotReady
		}

		return GapReport{}, fmt.Errorf("find gap from ai-service: %w", err)
	}

	gaps := make([]RankedGap, 0, len(res.Gaps))
	for _, g := range res.Gaps {
		gaps = append(gaps, RankedGap(g))
	}

	insights := make([]GapInsight, 0, len(res.Insights))
	for _, i := range res.Insights {
		insights = append(insights, GapInsight(i))
	}

	return GapReport{Gaps: gaps, Insights: insights}, nil
}
