package workspace

import (
	"context"
	"errors"
	"fmt"

	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgxpool"
)

type PostgresRepository struct {
	pool *pgxpool.Pool
}

func NewPostgresRepository(p *pgxpool.Pool) *PostgresRepository {
	return &PostgresRepository{pool: p}
}

func (r *PostgresRepository) Create(ctx context.Context, topic string) (Workspace, error) {
	const q = `
		INSERT INTO workspaces (topic) 
		VALUES ($1) 
		RETURNING id::text, topic, created_at
	`

	var w Workspace
	err := r.pool.QueryRow(ctx, q, topic).Scan(
		&w.ID,
		&w.Topic,
		&w.CreatedAt,
	)

	return w, err
}

func (r *PostgresRepository) Delete(ctx context.Context, id string) error {
	const q = `
		DELETE FROM workspaces
		WHERE id = $1
	`

	_, err := r.pool.Exec(ctx, q, id)
	if err != nil {
		return fmt.Errorf("failed to delete workspace: %w", err)
	}

	return nil
}

func (r *PostgresRepository) List(ctx context.Context) ([]Workspace, error) {
	const q = `
		SELECT id::text, topic, created_at 
		FROM workspaces 
		ORDER BY created_at DESC
	`

	rows, err := r.pool.Query(ctx, q)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	workspace := make([]Workspace, 0)
	for rows.Next() {
		var w Workspace
		if err := rows.Scan(
			&w.ID,
			&w.Topic,
			&w.CreatedAt,
		); err != nil {
			return nil, err
		}

		workspace = append(workspace, w)
	}
	return workspace, rows.Err()
}

func (r *PostgresRepository) FindByID(ctx context.Context, workspace_id string) (Workspace, error) {
	const q = `
		SELECT id::text, topic, created_at
		FROM workspaces
		WHERE id::text = $1
	`

	var workspace Workspace
	err := r.pool.QueryRow(ctx, q, workspace_id).Scan(&workspace.ID, &workspace.Topic, &workspace.CreatedAt)
	if errors.Is(err, pgx.ErrNoRows) {
		return Workspace{}, ErrWorkspaceNotFound
	}

	return workspace, err
}
