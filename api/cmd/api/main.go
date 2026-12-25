package main

import (
	"context"
	"log"
	"net/http"

	"github.com/aldzikra/nusagraf/internal/features/celah"
	"github.com/aldzikra/nusagraf/internal/features/paper"
	"github.com/aldzikra/nusagraf/internal/features/peta"
	"github.com/aldzikra/nusagraf/internal/features/search"
	"github.com/aldzikra/nusagraf/internal/features/tanya"
	"github.com/aldzikra/nusagraf/internal/server"
	"github.com/aldzikra/nusagraf/pkg/ai-client/openai"
	"github.com/aldzikra/nusagraf/pkg/config"
	"github.com/aldzikra/nusagraf/pkg/database"
	"github.com/aldzikra/nusagraf/pkg/middleware"
	"github.com/gin-gonic/gin"
)

func main() {
	var ctx context.Context = context.Background()

	cfg, err := config.Load()
	if err != nil {
		log.Fatalf("failed to load configurations: %v", err)
	}

	pool, err := database.Connect(cfg.DatabaseURL)
	if err != nil {
		log.Fatalf("failed connect to database: %v", err)
	}
	defer pool.Close()

	driver, err := database.ConnectGraph(cfg.Neo4jURI, cfg.Neo4jUser, cfg.Neo4jPass)
	if err != nil {
		log.Fatalf("failed to connect to neo4j: %v", err)
	}
	defer driver.Close(ctx)

	rt := gin.Default()
	rt.Use(middleware.CORSMiddleware(cfg.CORSOrigin))

	api := rt.Group("/api")
	api.GET("/health", func(ctx *gin.Context) {
		if err := pool.Ping(ctx); err != nil {
			ctx.JSON(http.StatusServiceUnavailable, gin.H{"error": "database unavailable"})
			return
		}
		ctx.JSON(http.StatusOK, gin.H{"message": "ok"})
	})

	// -- Search Wiring -- //
	searchRepo := search.NewNeo4jRepository(driver)
	searchUC := search.NewUsecase(searchRepo)

	// -- Paper Wiring -- //
	paperRepo := paper.NewNeo4jRepository(driver)
	paperUC := paper.NewUsecase(paperRepo)

	// -- Tanya Wiring -- //
	tanyaRepo := tanya.NewNeo4jRepository(driver)
	tanyaLLM := openai.NewOpenAICompatClient(
		cfg.LLM_BASE_URL,
		cfg.LLM_API_KEY,
		cfg.LLM_MODEL,
	)
	tanyaUC := tanya.NewUsecase(tanyaRepo, tanyaLLM)

	// -- Peta Wiring -- //
	petaRepo := peta.NewNeo4jRepository(driver)
	petaUC := peta.NewUseCase(petaRepo)

	// -- Celah Wiring -- //
	celahFinder := celah.NewAIGapFinder(cfg.AIUrlService)
	celahUC := celah.NewUsecase(celahFinder)

	server.RegisterRoutes(api, &server.RoutesHandler{
		Search: search.NewHandler(searchUC),
		Paper:  paper.NewHandler(*paperUC),
		Tanya:  tanya.NewHandler(tanyaUC),
		Peta:   peta.NewHandler(*petaUC),
		Celah:  celah.NewHandler(celahUC),
	})

	log.Println("Nusagraf API is ready")
	if err := rt.Run(":" + cfg.Port); err != nil {
		log.Fatalf("failed to start server: %v", err)
	}
}
