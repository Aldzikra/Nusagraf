package peta

import (
	"context"
	"fmt"
)

type Usecase struct {
	repo Repository
}

func NewUseCase(repo Repository) *Usecase {
	return &Usecase{repo: repo}
}

const DefaultLimit = 50
const MaxLimit = 200

func (u *Usecase) GetGraph(ctx context.Context, limit int) (*Graph, error) {
	if limit <= 0 {
		limit = DefaultLimit
	}

	if limit > MaxLimit {
		limit = MaxLimit
	}

	graph, err := u.repo.GetGraph(ctx, limit)
	if err != nil {
		return nil, fmt.Errorf("get graph: %w", err)
	}

	if len(graph.Nodes) == 0 {
		return nil, ErrEmptyGraph
	}

	return graph, nil
}
