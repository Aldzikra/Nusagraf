package auth

import (
	"context"
	"errors"
	"testing"
	"time"

	"github.com/google/uuid"
	"golang.org/x/crypto/bcrypt"
)

type mockRepo struct {
	usersByEmail map[string]User
	usersByID    map[string]User
}

func newMockRepo() *mockRepo {
	return &mockRepo{
		usersByEmail: make(map[string]User),
		usersByID:    make(map[string]User),
	}
}

func (m *mockRepo) Create(_ context.Context, user User) (User, error) {
	if _, exists := m.usersByEmail[user.Email]; exists {
		return User{}, ErrEmailTaken
	}
	user.ID = uuid.New()
	now := time.Now()
	user.CreatedAt = now
	user.UpdatedAt = now
	m.usersByEmail[user.Email] = user
	m.usersByID[user.ID.String()] = user
	return user, nil
}

func (m *mockRepo) FindByEmail(_ context.Context, email string) (User, error) {
	u, ok := m.usersByEmail[email]
	if !ok {
		return User{}, ErrUserNotFound
	}
	return u, nil
}

func (m *mockRepo) FindByID(_ context.Context, id string) (User, error) {
	u, ok := m.usersByID[id]
	if !ok {
		return User{}, ErrUserNotFound
	}
	return u, nil
}

func TestUsecaseCreateAndLogin(t *testing.T) {
	repo := newMockRepo()
	uc := NewUsecase(repo, []byte("test-secret-key"))
	ctx := context.Background()

	created, err := uc.Create(ctx, "Budi", "budi@nusagraf.id", "password123")
	if err != nil {
		t.Fatalf("Create failed: %v", err)
	}
	if created.ID == uuid.Nil {
		t.Fatal("expected non-nil UUID")
	}
	if err := bcrypt.CompareHashAndPassword([]byte(created.PasswordHash), []byte("password123")); err != nil {
		t.Fatalf("password hash mismatch: %v", err)
	}

	user, token, err := uc.Login(ctx, "budi@nusagraf.id", "password123")
	if err != nil {
		t.Fatalf("Login failed: %v", err)
	}
	if user.Email != "budi@nusagraf.id" {
		t.Fatalf("unexpected email: %s", user.Email)
	}
	if token == "" {
		t.Fatal("expected non-empty JWT token")
	}

	if _, _, err := uc.Login(ctx, "budi@nusagraf.id", "wrongpass"); !errors.Is(err, ErrInvalidCredentials) {
		t.Fatalf("expected ErrInvalidCredentials, got %v", err)
	}
	if _, _, err := uc.Login(ctx, "missing@nusagraf.id", "password123"); !errors.Is(err, ErrInvalidCredentials) {
		t.Fatalf("expected ErrInvalidCredentials for unknown user, got %v", err)
	}
}
