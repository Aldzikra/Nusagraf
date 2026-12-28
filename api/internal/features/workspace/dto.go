package workspace

type PrepareReq struct {
	ID    string `json:"id"`
	Topic string `json:"topic"`
}

type ProgressRes struct {
	Status    string `json:"status"`
	Papers    int    `json:"papers"`
	Extracted int    `json:"extracted"`
}
