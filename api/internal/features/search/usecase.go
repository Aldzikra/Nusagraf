package search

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

const MaxQty = 40

func (u *Usecase) Search(ctx context.Context, query string) ([]Paper, error) {
	q := strings.TrimSpace(query)
	if q == "" {
		return nil, ErrEmptyQuery
	}

	papers, err := u.repo.FindPapersByQuery(ctx, q, MaxQty)
	if err != nil {
		return nil, fmt.Errorf("failed to find papers: %w", err)
	}

	return papers, nil
}
