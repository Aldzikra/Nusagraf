package tanya

import (
	"context"
	"errors"
	"fmt"
	"net/http"
	"time"

	aiclient "github.com/aldzikra/nusagraf/pkg/ai-client"
)

type AIAnswerer struct {
	BaseUrl string
	Client  *http.Client
}

func NewAIAnswerer(baseUrl string) *AIAnswerer {
	return &AIAnswerer{
		BaseUrl: baseUrl,
		Client:  &http.Client{Timeout: 120 * time.Second},
	}
}

// bentuk jawaban dari Python
type aiAnswer struct {
	Text    string           `json:"text"`
	Sources []SourceResponse `json:"sources"`
}

func (a *AIAnswerer) Ask(ctx context.Context, question string, workspace_id string) (*Answer, error) {
	body := AskQuestion{Question: question, WorkspaceID: workspace_id}

	var res aiAnswer
	if err := aiclient.PostJSON(ctx, a.Client, a.BaseUrl+"/tanya", nil, body, &res); err != nil {
		var statusErr *aiclient.StatusError
		if errors.As(err, &statusErr) && statusErr.Code == http.StatusNotFound {
			return &Answer{}, ErrNoContext
		}

		return &Answer{}, fmt.Errorf("asking llm from ai-service: %w", err)
	}

	sources := make([]Source, 0, len(res.Sources))
	for _, s := range res.Sources {
		sources = append(sources, Source(s))
	}

	return &Answer{Text: res.Text, Sources: sources}, nil
}
