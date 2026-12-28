package workspace

import (
	"context"
	"errors"
	"fmt"
	"net/http"
	"net/url"
	"time"

	aiclient "github.com/aldzikra/nusagraf/pkg/ai-client"
)

type AIPreparer struct {
	BaseUrl string
	Client  *http.Client
}

func NewAIPreparer(baseUrl string) *AIPreparer {
	return &AIPreparer{BaseUrl: baseUrl, Client: &http.Client{Timeout: 15 * time.Second}}
}

func (p *AIPreparer) Start(ctx context.Context, id, topic string) error {
	in := PrepareReq{ID: id, Topic: topic}
	var out map[string]string

	if err := aiclient.PostJSON(ctx, p.Client, p.BaseUrl+"/workspaces", nil, in, &out); err != nil {
		return fmt.Errorf("start workspace in ai-service: %w", err)
	}

	return nil
}

func (p *AIPreparer) Progress(ctx context.Context, id string) (Progress, error) {
	endpoint := p.BaseUrl + "/workspaces/" + url.PathEscape(id)

	var res ProgressRes
	if err := aiclient.GetJSON(ctx, p.Client, endpoint, &res); err != nil {
		var statusErr *aiclient.StatusError
		if errors.As(err, &statusErr) && statusErr.Code == 404 {
			return Progress{}, ErrWorkspaceNotFound
		}
		return Progress{}, fmt.Errorf("get progress from ai-service: %w", err)
	}

	return Progress(res), nil
}
