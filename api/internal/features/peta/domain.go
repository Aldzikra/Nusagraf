package peta

import (
	"context"
	"errors"
)

var ErrEmptyGraph = errors.New("graph data is empty")

type Node struct {
	ID    string
	Label string
	Type  string
}

type Edge struct {
	Source string
	Target string
	Type   string
}

type Graph struct {
	Nodes []Node
	Edges []Edge
}

type Repository interface {
	GetGraph(ctx context.Context, workspace_id string) (*Graph, error)
}
