package workspace

import (
	"errors"
	"log"
	"net/http"

	"github.com/gin-gonic/gin"
)

type Handler struct {
	uc *Usecase
}

func NewHandler(uc *Usecase) *Handler {
	return &Handler{uc: uc}
}

func (h *Handler) Create(c *gin.Context) {
	var req CreateReq
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": "invalid request body"})
		return
	}

	res, err := h.uc.Create(c.Request.Context(), req.Topic)
	if err != nil {
		if errors.Is(err, ErrInvalidTopic) {
			c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
			return
		}

		log.Printf("workspace: %v", err)
		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	c.JSON(http.StatusAccepted, gin.H{"data": WorkspaceRes(res)})
}

func (h *Handler) List(c *gin.Context) {
	workspaces, err := h.uc.List(c.Request.Context())
	if err != nil {
		if errors.Is(err, ErrWorkspaceNotFound) {
			c.JSON(http.StatusNotFound, gin.H{"error": err.Error()})
			return
		}

		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	res := make([]WorkspaceRes, 0)
	for _, w := range workspaces {
		res = append(res, WorkspaceRes(w))
	}

	c.JSON(http.StatusOK, gin.H{"data": res})
}

func (h *Handler) Progress(c *gin.Context) {
	id := c.Param("id")

	res, err := h.uc.Progress(c.Request.Context(), id)
	if err != nil {
		if errors.Is(err, ErrWorkspaceNotFound) {
			c.JSON(http.StatusNotFound, gin.H{"error": err.Error()})
			return
		}

		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	c.JSON(http.StatusOK, gin.H{"data": ProgressRes(res)})
}

func (h *Handler) Retry(c *gin.Context) {
	id := c.Param("id")

	if err := h.uc.Retry(c.Request.Context(), id); err != nil {
		if errors.Is(err, ErrWorkspaceNotFound) {
			c.JSON(http.StatusNotFound, gin.H{"error": err.Error()})
			return
		}

		log.Printf("workspace: %v", err)
		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	c.JSON(http.StatusAccepted, gin.H{"data": gin.H{"status": "preparing"}})
}
