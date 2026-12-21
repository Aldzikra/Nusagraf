package celah

type PaperSummaryRes struct {
	ID       string `json:"id"`
	Title    string `json:"title"`
	Year     int    `json:"year"`
	Abstract string `json:"abstract"`
	DOI      string `json:"doi"`
	Language string `json:"language"`
}

type GapResultRes struct {
	Topic      string            `json:"topic"`
	PaperCount int               `json:"paper_count"`
	Papers     []PaperSummaryRes `json:"papers"`
	Analysis   string            `json:"analysis"`
}

func ToGapResponse(g GapResult) GapResultRes {
	res := make([]PaperSummaryRes, 0, len(g.Papers))
	for _, p := range g.Papers {
		res = append(res, PaperSummaryRes{
			ID:       p.ID,
			Title:    p.Title,
			Year:     p.Year,
			Abstract: p.Abstract,
			DOI:      p.DOI,
			Language: p.Language,
		})
	}

	return GapResultRes{Topic: g.Topic, PaperCount: g.PaperCount, Papers: res, Analysis: g.Analysis}
}
