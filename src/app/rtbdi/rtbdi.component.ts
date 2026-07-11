import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { JsonPipe } from '@angular/common';

@Component({
  selector: 'app-rtbdi',
  standalone: true,
  imports: [JsonPipe],
  templateUrl: './rtbdi.component.html',
  styleUrls: ['./rtbdi.component.css']
})
export class RtbdiComponent {
  data: any;
    constructor(private http: HttpClient) {}

    ngOnInit() {
      
        this.runPhpTask({ message: 'Hello from Angular!' }).subscribe(response => {
          this.data = response;
          console.log('Response from PHP:', response);
        }, error => {
          console.error('Error:', error);
        });
    }

    runPhpTask(data: object): Observable<any> {
      const url = 'http://roblackboard19/dev/FJL_BB/Python/hello.php'; // Update with your actual PHP endpoint
      return this.http.post(url, { data });
    }
    test() {
      console.log('Test function called');
    }
}
