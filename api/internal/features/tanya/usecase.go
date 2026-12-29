package tanya

import (
	"context"
	"strings"
)

type Usecase struct {
	answer Answerer
}

func NewUsecase(answer Answerer) *Usecase {
	return &Usecase{answer: answer}
}

func (u *Usecase) Ask(ctx context.Context, question string, workspace_id string) (*Answer, error) {
	question = strings.TrimSpace(question)
	if question == "" {
		return &Answer{}, ErrInvalidQuestion
	}

	return u.answer.Ask(ctx, question, workspace_id)
}
