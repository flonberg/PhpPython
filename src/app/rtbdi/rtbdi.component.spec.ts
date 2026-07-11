import { ComponentFixture, TestBed } from '@angular/core/testing';

import { RtbdiComponent } from './rtbdi.component';

describe('RtbdiComponent', () => {
  let component: RtbdiComponent;
  let fixture: ComponentFixture<RtbdiComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [RtbdiComponent]
    })
    .compileComponents();
    
    fixture = TestBed.createComponent(RtbdiComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
