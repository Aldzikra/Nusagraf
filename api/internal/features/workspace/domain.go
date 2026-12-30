package workspace

import (
	"context"
	"errors"
	"time"
)

var (
	ErrInvalidTopic      = errors.New("invalid topic")
	ErrWorkspaceNotFound = errors.New("workspace not found")
)

type Workspace struct {
	ID        string
	Topic     string
	CreatedAt time.Time
}

type Progress struct {
	Status    string
	Papers    int
	Extracted int
}

type Repository interface {
	Create(ctx context.Context, topic string) (Workspace, error)
	Delete(ctx context.Context, id string) error
	List(ctx context.Context) ([]Workspace, error)
	FindByID(ctx context.Context, workspace_id string) (Workspace, error)
}

type Preparer interface {
	Start(ctx context.Context, id, topic string) error
	Progress(ctx context.Context, id string) (Progress, error)
}
