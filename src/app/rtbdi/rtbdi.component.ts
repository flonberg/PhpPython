import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { TaskService } from '../task.service';

@Component({
  selector: 'app-rtbdi',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './rtbdi.component.html',
  styleUrl: './rtbdi.component.css',
})
export class RtbdiComponent {
  loading = false;
  cleanedText = '';
  errorMessage = '';

  constructor(private taskService: TaskService) {}

  onLoadRtbdi(): void {
    this.loading = true;
    this.errorMessage = '';
    this.cleanedText = '';

    this.taskService.runPhpTask({}).subscribe({
      next: (res) => {
        if (res.success) {
          this.cleanedText = res.cleaned_text ?? '';
        } else {
          this.errorMessage = res.error ?? 'Unknown error';
        }
        this.loading = false;
      },
      error: (err) => {
        this.errorMessage = 'Request failed: ' + (err.message ?? err);
        this.loading = false;
      },
    });
  }
}