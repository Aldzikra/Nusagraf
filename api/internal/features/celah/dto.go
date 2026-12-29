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

type RankedGapRes struct {
	Name        string `json:"name"`
	Alone       int    `json:"alone"`
	Both        int    `json:"both"`
	BothAllTime int    `json:"both_all_time"`
	Score       int    `json:"score"`
}

type GapInsightRes struct {
	Title     string   `json:"title"`
	Topics    []string `json:"topics"`
	Reason    string   `json:"reason"`
	Direction string   `json:"direction"`
}

type GapReportRes struct {
	Gaps     []RankedGapRes  `json:"gaps"`
	Insights []GapInsightRes `json:"insights"`
}

func ToReportResponse(r GapReport) GapReportRes {
	gaps := make([]RankedGapRes, 0, len(r.Gaps))
	for _, g := range r.Gaps {
		gaps = append(gaps, RankedGapRes(g))
	}

	insights := make([]GapInsightRes, 0, len(r.Insights))
	for _, i := range r.Insights {
		insights = append(insights, GapInsightRes(i))
	}

	return GapReportRes{Gaps: gaps, Insights: insights}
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
