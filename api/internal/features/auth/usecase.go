package auth

import (
	"context"
	"errors"
	"time"

	"github.com/golang-jwt/jwt/v5"
	"golang.org/x/crypto/bcrypt"
)

type Usecase struct {
	repo   PostgresRepository
	secret []byte
}

func NewUsecase(r *PostgresRepository, s []byte) *Usecase {
	return &Usecase{repo: *r, secret: s}
}

func (u *Usecase) Create(ctx context.Context, name, email, password string) (User, error) {
	// 1. hash password dengan bcrypt
	hashed, err := bcrypt.GenerateFromPassword([]byte(password), bcrypt.DefaultCost)
	if err != nil {
		return User{}, err
	}

	user := User{
		Name:         name,
		Email:        email,
		PasswordHash: string(hashed),
	}

	// 2. simpan lewat repo.Create
	return u.repo.Create(ctx, user)
}

func (u *Usecase) Login(ctx context.Context, email, password string) (User, string, error) {
	// 1. repo.FindByEmail. Kalau ErrUserNotFound, kembalikan ErrInvalidCredentials
	res, err := u.repo.FindByEmail(ctx, email)
	if err != nil {
		if errors.Is(err, ErrUserNotFound) {
			return User{}, "", ErrInvalidCredentials
		}

		return User{}, "", err
	}

	// 2. bcrypt.CompareHashAndPassword. Kalau gagal, kembalikan ErrInvalidCredentials juga
	if err := bcrypt.CompareHashAndPassword([]byte(res.PasswordHash), []byte(password)); err != nil {
		return User{}, "", ErrInvalidCredentials
	}

	// 3. buat token, lalu kembalikan user dan tokennya
	token, err := u.NewAccessToken(res.ID.String())
	if err != nil {
		return User{}, "", err
	}

	return res, token, nil
}

func (u *Usecase) FindByEmail(ctx context.Context, email string) (User, error) {
	return u.repo.FindByEmail(ctx, email)
}

func (u *Usecase) FindByID(ctx context.Context, id string) (User, error) {
	return u.repo.FindByID(ctx, id)
}

func (u *Usecase) NewAccessToken(user_id string) (string, error) {
	claims := jwt.MapClaims{
		"user_id": user_id,
		"exp":     time.Now().Add(15 * time.Minute).Unix(),
	}

	return jwt.NewWithClaims(jwt.SigningMethodHS256, claims).SignedString(u.secret)
}
