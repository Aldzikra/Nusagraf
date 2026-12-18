package paper

type PaperResponse struct {
	ID           string `json:"id"`
	Title        string `json:"title"`
	Abstract     string `json:"abstract"`
	Year         int    `json:"year"`
	DOI          string `json:"doi"`
	CitedByCount int    `json:"cited_by_count"`
	Language     string `json:"language"`
}

func toPaperResponses(papers *Paper) PaperResponse {
	return PaperResponse{
		ID:           papers.ID,
		Title:        papers.Title,
		Abstract:     papers.Abstract,
		Year:         papers.Year,
		DOI:          papers.DOI,
		CitedByCount: papers.CitedByCount,
		Language:     papers.Language,
	}
}
