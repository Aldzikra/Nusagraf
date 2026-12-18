package tanya

import (
	"context"
	"fmt"
	"strings"
)

const defaultContextLimit = 5

const systemPrompt = `Kamu adalah asisten riset ilmiah Nusagraf.
Jawab pertanyaan pengguna HANYA berdasarkan daftar paper sumber yang diberikan.
Jika informasi tidak tersedia di sumber, katakan dengan jujur bahwa data belum mencukupi.`

type Usecase struct {
	repo Repository
	llm  LLMClient
}

func NewUsecase(repo Repository, llm LLMClient) *Usecase {
	return &Usecase{repo: repo, llm: llm}
}

func (u *Usecase) Ask(ctx context.Context, question string) (*Answer, error) {
	q := strings.TrimSpace(question)
	if q == "" {
		return nil, ErrInvalidQuestion
	}

	sources, err := u.repo.FindRelevant(ctx, q, defaultContextLimit)
	if err != nil {
		return nil, fmt.Errorf("find relevant papers: %w", err)
	}

	if len(sources) == 0 {
		return nil, ErrNoContext
	}

	userPrompt := buildUserPrompt(q, sources)

	text, err := u.llm.Ask(ctx, systemPrompt, userPrompt)
	if err != nil {
		return nil, fmt.Errorf("ask llm: %w", err)
	}

	return &Answer{
		Text:    text,
		Sources: sources,
	}, nil
}

func buildUserPrompt(question string, sources []Source) string {
	var b strings.Builder
	b.WriteString("sumber paper:\n")
	for i, s := range sources {
		fmt.Fprintf(&b, "\n[%d] %s (%d)\n", i+1, s.Title, s.Year)
		if s.Abstract != "" {
			fmt.Fprintf(&b, "Abstrak: %s\n", s.Abstract)
		}

		if s.DOI != "" {
			fmt.Fprintf(&b, "DOI: %s\n", s.DOI)
		}
	}

	fmt.Fprintf(&b, "\npertanyaan: %s", question)
	return b.String()
}
