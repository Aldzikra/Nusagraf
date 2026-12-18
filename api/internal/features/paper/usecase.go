package paper

import (
	"context"
	"fmt"
	"strings"
)

type Usecase struct {
	repo Repository
}

func NewUsecase(repo Repository) *Usecase {
	return &Usecase{repo: repo}
}

func (u *Usecase) FindByID(ctx context.Context, id string) (*Paper, error) {
	paperId := strings.TrimSpace(id)
	if paperId == "" {
		return nil, ErrNotFound
	}

	paper, err := u.repo.FindByID(ctx, paperId)
	if err != nil {
		return nil, fmt.Errorf("failed to get paper: %w", err)
	}

	return paper, nil
}
