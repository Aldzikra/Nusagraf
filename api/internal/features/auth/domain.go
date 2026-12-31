package auth

import (
	"context"
	"time"
	"uuid"
)

type User struct {
	ID           uuid.UUID
	Email        string
	PasswordHash string
	Name         string
	CreatedAt    time.Time
	UpdatedAt    time.Time
}

type Repository interface {
	Register(ctx context.Context, name, pass, email string) (User, error)
	Login(ctx context.Context, email, pass string) (User, error)
	Update(ctx context.Context, id string) (User, error)
	Delete(ctx context.Context, id string) error
	GetAllUsers(ctx context.Context) ([]User, error)
	GetUserByID(ctx context.Context, id string) (User, error)
}
