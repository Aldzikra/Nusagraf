package paper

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

func (r *Neo4jRepository) FindByID(ctx context.Context, id string) (*Paper, error) {
	const q = `
		MATCH (p:Paper {id: $id})
		RETURN
			p.id                        AS id,
			p.title                     AS title,
			coalesce(p.year, 0)         AS year,
			coalesce(p.abstract, "")    AS abstract,
			coalesce(p.doi, "")         AS doi,
			coalesce(p.citedByCount, 0) AS citedByCount,
			coalesce(p.language, "")    AS language
		LIMIT 1
	`

	result, err := neo4j.ExecuteQuery(ctx, r.driver, q, map[string]any{"id": id}, neo4j.EagerResultTransformer)
	if err != nil {
		return nil, fmt.Errorf("find paper: %w", err)
	}

	if len(result.Records) == 0 {
		return nil, ErrNotFound
	}

	row := result.Records[0].AsMap()
	paper := &Paper{
		ID:           row["id"].(string),
		Title:        row["title"].(string),
		Year:         int(row["year"].(int64)),
		Abstract:     row["abstract"].(string),
		DOI:          row["doi"].(string),
		CitedByCount: int(row["citedByCount"].(int64)),
		Language:     row["language"].(string),
	}

	return paper, nil
}
