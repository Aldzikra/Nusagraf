package celah

import (
	"context"
	"fmt"

	"github.com/neo4j/neo4j-go-driver/v5/neo4j"
)

type Neo4jRepository struct {
	driver neo4j.DriverWithContext
}

func NewNeo4jRepository(d neo4j.DriverWithContext) *Neo4jRepository {
	return &Neo4jRepository{driver: d}
}

func (r *Neo4jRepository) FindPaperByTopic(ctx context.Context, topic string) ([]PaperSummary, error) {
	const q = `
		MATCH (p:Paper)
		OPTIONAL MATCH (p)-[:DISCUSSES]->(t:Topic)
		WITH p, t
		WHERE toLower(coalesce(p.title, "")) CONTAINS toLower($topic)
			OR toLower(coalesce(t.name, "")) CONTAINS toLower($topic)
		RETURN DISTINCT p.id AS id, p.title AS title, p.year AS year, p.abstract AS abstract, p.doi AS doi, p.language AS language
	`

	res, err := neo4j.ExecuteQuery(ctx, r.driver, q, map[string]any{"topic": topic}, neo4j.EagerResultTransformer, neo4j.ExecuteQueryWithDatabase(""))
	if err != nil {
		return nil, fmt.Errorf("query find paper by topic: %w", err)
	}

	papers := make([]PaperSummary, 0, len(res.Records))
	for _, rec := range res.Records {
		p := PaperSummary{
			ID:       getString(rec, "id"),
			Title:    getString(rec, "title"),
			Year:     getInt(rec, "year"),
			Abstract: getString(rec, "abstract"),
			DOI:      getString(rec, "doi"),
			Language: getString(rec, "language"),
		}

		papers = append(papers, p)

	}

	return papers, nil
}

func getString(rec *neo4j.Record, key string) string {
	v, ok := rec.Get(key)
	if !ok {
		return ""
	}

	s, ok := v.(string)
	if !ok {
		return ""
	}

	return s
}

func getInt(rec *neo4j.Record, key string) int {
	v, ok := rec.Get(key)
	if !ok {
		return 0
	}

	n, ok := v.(int64)
	if !ok {
		return 0
	}

	return int(n)
}
