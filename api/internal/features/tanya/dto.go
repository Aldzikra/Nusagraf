package tanya

type AskQuestion struct {
	Question    string `json:"question" binding:"required"`
	WorkspaceID string `json:"workspace_id,omitempty"`
}

type SourceResponse struct {
	ID       string `json:"id"`
	Title    string `json:"title"`
	Year     int    `json:"year"`
	Abstract string `json:"abstract"`
	DOI      string `json:"doi"`
}

type AskResponse struct {
	Answer  string           `json:"answer"`
	Sources []SourceResponse `json:"sources"`
}

func toAskResponse(answer *Answer) AskResponse {
	res := make([]SourceResponse, 0, len(answer.Sources))
	for _, p := range answer.Sources {
		res = append(res, SourceResponse{
			ID:       p.ID,
			Title:    p.Title,
			Year:     p.Year,
			Abstract: p.Abstract,
			DOI:      p.DOI,
		})
	}

	return AskResponse{
		Answer:  answer.Text,
		Sources: res,
	}
}
