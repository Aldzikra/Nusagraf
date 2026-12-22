package celah

import (
	"context"
	"fmt"
	"strings"
)

type Usecase struct {
	repo Repository
	llm  LLMClient
}

func NewUsecase(r Repository, llm LLMClient) *Usecase {
	return &Usecase{repo: r, llm: llm}
}

func (u *Usecase) FindGap(ctx context.Context, topic string) (GapResult, error) {
	input := strings.TrimSpace(topic)
	if input == "" {
		return GapResult{}, ErrInvalidTopic
	}

	papers, err := u.repo.FindPaperByTopic(ctx, input)
	if err != nil {
		return GapResult{}, fmt.Errorf("finding paper by topic: %w", err)
	}

	if len(papers) == 0 {
		return GapResult{}, ErrTopicNotFound
	}

	systemPrompt := `Kamu adalah asisten riset akademik. Berdasarkan daftar paper yang diberikan, 
	analisis celah penelitian (research gap) secara ringkas dan terstruktur dalam bahasa Indonesia:
	1. Tema yang sudah banyak dibahas
	2. Celah atau aspek yang belum banyak diteliti
	3. Saran arah riset lanjutan
	`

	var userPrompt strings.Builder
	fmt.Fprintf(&userPrompt, "Topik: %s\n\nDaftar paper:\n", input)
	for i, p := range papers {
		fmt.Fprintf(&userPrompt, "%d. %s (%d)\nAbstrak: %s\n\n", i+1, p.Title, p.Year, p.Abstract)
	}

	analysis, err := u.llm.Ask(ctx, systemPrompt, userPrompt.String())
	if err != nil {
		return GapResult{}, fmt.Errorf("asking llm for research gap: %w", err)
	}

	return GapResult{
		Topic:      input,
		PaperCount: len(papers),
		Papers:     papers,
		Analysis:   analysis,
	}, nil
}
