package search

type PaperResponse struct {
	ID           string `json:"id"`
	Title        string `json:"title"`
	Abstract     string `json:"abstract"`
	Year         int    `json:"year"`
	DOI          string `json:"doi"`
	CitedByCount int    `json:"cited_by_count"`
	Language     string `json:"language"`
}

func toPaperResponses(papers []Paper) []PaperResponse {
	res := make([]PaperResponse, 0, len(papers))
	for _, p := range papers {
		res = append(res, PaperResponse{
			ID:           p.ID,
			Title:        p.Title,
			Year:         p.Year,
			Abstract:     p.Abstract,
			DOI:          p.DOI,
			CitedByCount: p.CitedByCount,
			Language:     p.Language,
		})
	}

	return res
}
