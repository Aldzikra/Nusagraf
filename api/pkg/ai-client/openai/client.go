package openai

import (
	"context"
	"fmt"
	"net/http"
	"strings"
	"time"

	aiclient "github.com/aldzikra/nusagraf/pkg/ai-client"
)

type OpenAICompatClient struct {
	baseURL string
	apiKey  string
	Model   string
	Client  *http.Client
}

func NewOpenAICompatClient(baseURL, apiKey, Model string) *OpenAICompatClient {
	return &OpenAICompatClient{
		baseURL: strings.TrimRight(baseURL, "/"),
		apiKey:  apiKey,
		Model:   Model,
		Client:  &http.Client{Timeout: 10 * time.Second},
	}
}

func (c *OpenAICompatClient) Ask(ctx context.Context, systemPrompt, userPrompt string) (string, error) {
	body := ChatReq{
		Model:  c.Model,
		Stream: false,
		Messages: []ChatMsg{
			{Role: "system", Content: systemPrompt},
			{Role: "user", Content: userPrompt},
		},
	}

	headers := map[string]string{}
	if c.apiKey != "" {
		headers["Authorization"] = "Bearer " + c.apiKey
	}

	var res ChatRes
	if err := aiclient.PostJSON(ctx, c.Client, c.baseURL+"/chat/completions", headers, body, &res); err != nil {
		return "", fmt.Errorf("post chat completions: %w", err)
	}

	if res.Error != nil {
		return "", fmt.Errorf("openai error: %s", res.Error.Message)
	}

	if len(res.Choices) == 0 {
		return "", fmt.Errorf("openai returned empty choices")
	}

	return strings.TrimSpace(res.Choices[0].Message.Content), nil
}
