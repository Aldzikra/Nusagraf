package celah

import (
	"context"
	"strings"
)

type Usecase struct {
	finder GapFinder
}

func NewUsecase(finder GapFinder) *Usecase {
	return &Usecase{finder: finder}
}

func (u *Usecase) FindGap(ctx context.Context, topic string) (GapResult, error) {
	// 1. rapikan topic, kalau kosong kembalikan ErrInvalidTopic
	topic = strings.TrimSpace(topic)
	if topic == "" {
		return GapResult{}, ErrInvalidTopic
	}

	// 2. return hasil dari u.finder
	return u.finder.FindGap(ctx, topic)
}
