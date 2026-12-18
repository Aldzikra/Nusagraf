package openai

type ChatMsg struct {
	Role    string `json:"role"`
	Content string `json:"content"`
}

type ChatReq struct {
	Model    string    `json:"model"`
	Messages []ChatMsg `json:"messages"`
}

type ChatRes struct {
	Choices []struct {
		Message ChatMsg `json:"message"`
	} `json:"choices"`
	Error *struct {
		Message string `json:"message"`
	} `json:"error,omitempty"`
}
