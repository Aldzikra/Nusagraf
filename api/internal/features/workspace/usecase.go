package workspace

import (
	"context"
	"fmt"
	"strings"
)

type Usecase struct {
	repo     Repository
	preparer Preparer
}

func NewUsecase(r Repository, pr Preparer) *Usecase {
	return &Usecase{repo: r, preparer: pr}
}

func (u *Usecase) Create(ctx context.Context, topic string) (Workspace, error) {
	topic = strings.TrimSpace(topic)
	if topic == "" {
		return Workspace{}, ErrInvalidTopic
	}

	res, err := u.repo.Create(ctx, topic)
	if err != nil {
		return Workspace{}, fmt.Errorf("failed to create workspace: %w", err)
	}

	if err := u.preparer.Start(ctx, res.ID, topic); err != nil {
		_ = u.repo.Delete(ctx, res.ID)
		return Workspace{}, fmt.Errorf("failed to start workspace: %w", err)
	}

	return res, nil
}

func (u *Usecase) List(ctx context.Context) ([]Workspace, error) {
	return u.repo.List(ctx)
}

func (u *Usecase) Progress(ctx context.Context, id string) (Progress, error) {
	return u.preparer.Progress(ctx, id)
}

func (u *Usecase) Retry(ctx context.Context, id string) error {
	workspace, err := u.repo.FindByID(ctx, id)
	if err != nil {
		return err
	}

	if err := u.preparer.Start(ctx, id, workspace.Topic); err != nil {
		return fmt.Errorf("failed to retry workspace: %w", err)
	}

	return nil
}
