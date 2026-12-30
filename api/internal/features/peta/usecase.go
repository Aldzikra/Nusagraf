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

func (u *Usecase) GetGraph(ctx context.Context, workspace_id string) (*Graph, error) {

	graph, err := u.repo.GetGraph(ctx, workspace_id)
	if err != nil {
		return nil, fmt.Errorf("get graph: %w", err)
	}

	if len(graph.Nodes) == 0 {
		return nil, ErrEmptyGraph
	}

	return graph, nil
}
