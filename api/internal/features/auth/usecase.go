package auth

import "context"

type Usecase struct {
	repo PostgresRepository
}

func NewUsecase(r *PostgresRepository) *Usecase {
	return &Usecase{repo: *r}
}

func (u *Usecase) Create(ctx context.Context, user User) (User, error) {
	return u.repo.Create(ctx, user)
}

func (u *Usecase) FindByEmail(ctx context.Context, email string) (User, error) {
	return u.repo.FindByEmail(ctx, email)
}
