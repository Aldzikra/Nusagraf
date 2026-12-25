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
