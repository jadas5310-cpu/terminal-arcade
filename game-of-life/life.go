package main

import (
	"fmt"
	"math/rand"
	"time"
)

const (
	rows = 22
	cols = 50
)

func main() {
	grid := make([][]bool, rows)
	for r := range grid {
		grid[r] = make([]bool, cols)
		for c := range grid[r] {
			grid[r][c] = rand.Intn(4) == 0 // ~25% initial alive cells
		}
	}

	for gen := 1; ; gen++ {
		fmt.Print("\x1B[2J\x1B[H")
		fmt.Printf("CONWAY'S GAME OF LIFE (Go) | Generation: %d | Ctrl+C to quit\n", gen)
		for r := 0; r < rows; r++ {
			for c := 0; c < cols; c++ {
				if grid[r][c] {
					fmt.Print("\033[32m#\033[0m")
				} else {
					fmt.Print(" ")
				}
			}
			fmt.Println()
		}

		next := make([][]bool, rows)
		for r := 0; r < rows; r++ {
			next[r] = make([]bool, cols)
			for c := 0; c < cols; c++ {
				neighbors := 0
				for dr := -1; dr <= 1; dr++ {
					for dc := -1; dc <= 1; dc++ {
						if dr == 0 && dc == 0 {
							continue
						}
						nr, nc := (r+dr+rows)%rows, (c+dc+cols)%cols
						if grid[nr][nc] {
							neighbors++
						}
					}
				}
				if grid[r][c] && (neighbors == 2 || neighbors == 3) {
					next[r][c] = true
				} else if !grid[r][c] && neighbors == 3 {
					next[r][c] = true
				}
			}
		}
		grid = next
		time.Sleep(120 * time.Millisecond)
	}
}

